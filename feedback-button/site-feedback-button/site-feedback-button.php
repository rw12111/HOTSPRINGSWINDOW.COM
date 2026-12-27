<?php
/**
 * Plugin Name: Site Feedback Button
 * Description: Adds a "Report a problem" button to every page. Reports are saved under Feedback in the dashboard and emailed to the site administrator.
 * Version: 1.0.0
 * Requires at least: 6.0
 * Requires PHP: 7.4
 * License: GPL-2.0-or-later
 */

defined( 'ABSPATH' ) || exit;

const SFB_TYPE       = 'site_feedback';
const SFB_MAX_LENGTH = 4000;
const SFB_RATE_LIMIT = 10; // Reports per visitor address in each 10-minute window.

/* ---------- Storage ---------- */

add_action( 'init', function () {
	// Reports can hold visitors' email addresses, so only administrators may see them.
	$admin_only = array_fill_keys(
		array( 'edit_post', 'read_post', 'delete_post', 'edit_posts', 'edit_others_posts', 'publish_posts', 'read_private_posts', 'delete_posts' ),
		'manage_options'
	);
	register_post_type( SFB_TYPE, array(
		'labels'       => array(
			'name'          => 'Feedback',
			'singular_name' => 'Feedback',
			'edit_item'     => 'Feedback report',
			'search_items'  => 'Search feedback',
			'not_found'     => 'No feedback yet.',
		),
		'public'       => false,
		'show_ui'      => true,
		'show_in_rest' => false,
		'menu_icon'    => 'dashicons-megaphone',
		'supports'     => false,
		'map_meta_cap' => false,
		'capabilities' => $admin_only + array( 'create_posts' => 'do_not_allow' ),
	) );
} );

/* ---------- Receiving a report ---------- */

add_action( 'rest_api_init', function () {
	// Public on purpose: visitors are not logged in. No nonce, because page caches would serve expired ones.
	register_rest_route( 'site-feedback/v1', '/reports', array(
		'methods'             => 'POST',
		'permission_callback' => '__return_true',
		'callback'            => 'sfb_receive',
	) );
} );

function sfb_receive( WP_REST_Request $request ) {
	$field = function ( $name ) use ( $request ) {
		$value = $request->get_param( $name );
		return is_string( $value ) ? trim( wp_check_invalid_utf8( $value ) ) : '';
	};

	// Hidden field that people never see. Bots fill it in; let them think it worked.
	if ( '' !== $field( 'website' ) ) {
		return new WP_REST_Response( array( 'ok' => true ), 201 );
	}

	$message = str_replace( "\r\n", "\n", $field( 'message' ) ); // Browsers send CRLF but count it as one character.
	$email   = $field( 'email' );
	$page    = esc_url_raw( $field( 'page' ), array( 'http', 'https' ) );

	if ( '' === $message ) {
		return new WP_Error( 'sfb_empty', 'Please tell us what went wrong.', array( 'status' => 400 ) );
	}
	if ( mb_strlen( $message ) > SFB_MAX_LENGTH ) {
		return new WP_Error( 'sfb_long', 'That message is too long. Please shorten it.', array( 'status' => 400 ) );
	}
	if ( '' !== $email && ! is_email( $email ) ) {
		return new WP_Error( 'sfb_email', 'That email address does not look right. Fix it or leave it blank.', array( 'status' => 400 ) );
	}

	$address = isset( $_SERVER['REMOTE_ADDR'] ) ? $_SERVER['REMOTE_ADDR'] : '';
	$key     = 'sfb_' . wp_hash( $address . '|' . floor( time() / 600 ) );
	$count   = (int) get_transient( $key );
	if ( $count >= SFB_RATE_LIMIT ) {
		return new WP_Error( 'sfb_busy', 'Too many reports just now. Please try again in 10 minutes.', array( 'status' => 429 ) );
	}
	set_transient( $key, $count + 1, 600 );

	$summary = wp_html_excerpt( esc_html( preg_replace( '/\s+/u', ' ', $message ) ), 80, '…' );
	// wp_insert_post() removes one level of slashes, so add one to keep the text exact.
	$id = wp_insert_post( wp_slash( array(
		'post_type'   => SFB_TYPE,
		'post_status' => 'private',
		'post_title'  => $summary,
		'meta_input'  => array(
			'_sfb_message' => $message,
			'_sfb_email'   => $email,
			'_sfb_page'    => $page,
		),
	) ), true );
	if ( is_wp_error( $id ) || ! $id ) {
		return new WP_Error( 'sfb_save', 'Sorry, we could not save that. Please try again.', array( 'status' => 500 ) );
	}

	// The report is already saved, so a mail failure is not the visitor's problem.
	$site    = wp_specialchars_decode( get_option( 'blogname' ), ENT_QUOTES );
	$headers = '' !== $email ? array( 'Reply-To: ' . $email ) : array();
	$body    = $message
		. "\n\nPage: " . ( $page ? $page : 'not given' )
		. "\nReply to: " . ( $email ? $email : 'not given' )
		. "\n\nAll reports: " . admin_url( 'edit.php?post_type=' . SFB_TYPE );
	$sent    = wp_mail( get_option( 'admin_email' ), "[$site] Problem reported", $body, $headers );
	update_post_meta( $id, '_sfb_emailed', $sent ? 'yes' : 'no' );

	return new WP_REST_Response( array( 'ok' => true ), 201 );
}

/* ---------- Dashboard ---------- */

add_filter( 'manage_' . SFB_TYPE . '_posts_columns', function () {
	return array(
		'cb'        => '<input type="checkbox">',
		'title'     => 'Report',
		'sfb_page'  => 'Page',
		'sfb_email' => 'Reply to',
		'date'      => 'Date',
	);
} );

add_action( 'manage_' . SFB_TYPE . '_posts_custom_column', function ( $column, $id ) {
	if ( 'sfb_page' === $column || 'sfb_email' === $column ) {
		echo sfb_link( $id, $column ); // Escaped in sfb_link().
	}
}, 10, 2 );

function sfb_link( $id, $what ) {
	$value = (string) get_post_meta( $id, '_' . $what, true );
	if ( '' === $value ) {
		return '—';
	}
	$href = 'sfb_email' === $what ? 'mailto:' . $value : $value;
	return '<a href="' . esc_url( $href ) . '">' . esc_html( $value ) . '</a>';
}

add_action( 'add_meta_boxes_' . SFB_TYPE, function () {
	remove_meta_box( 'submitdiv', SFB_TYPE, 'side' );
	remove_meta_box( 'slugdiv', SFB_TYPE, 'normal' );
	add_meta_box( 'sfb_report', 'Report', function ( $post ) {
		echo '<p style="white-space:pre-wrap;font-size:15px">' . esc_html( get_post_meta( $post->ID, '_sfb_message', true ) ) . '</p>';
		echo '<p><strong>Page:</strong> ' . sfb_link( $post->ID, 'sfb_page' ) . '</p>';
		echo '<p><strong>Reply to:</strong> ' . sfb_link( $post->ID, 'sfb_email' ) . '</p>';
		if ( 'no' === get_post_meta( $post->ID, '_sfb_emailed', true ) ) {
			echo '<p><strong>The email alert for this report could not be sent.</strong> Check your site’s email setup.</p>';
		}
	}, SFB_TYPE, 'normal' );
} );

/* ---------- Button and form ---------- */

add_action( 'wp_footer', function () {
	?>
<style>
.sfb-open,.sfb,.sfb *{box-sizing:border-box;font-family:system-ui,sans-serif}
.sfb-open{position:fixed;right:16px;bottom:16px;z-index:9990;box-shadow:0 2px 8px rgba(0,0,0,.3)}
.sfb-open,.sfb button{min-height:44px;padding:10px 18px;border:1px solid #26221f;border-radius:6px;background:#26221f;color:#fff;font-size:16px;font-weight:600;line-height:1.3;cursor:pointer}
.sfb button.sfb-close{background:#fff;color:#26221f}
.sfb button:disabled{opacity:.6;cursor:default}
.sfb-open:focus-visible,.sfb :focus-visible{outline:3px solid #2f6fde;outline-offset:2px}
.sfb{width:min(440px,calc(100vw - 32px));max-height:calc(100vh - 32px);overflow:auto;margin:auto;padding:24px;border:0;border-radius:10px;background:#fff;color:#26221f;font-size:16px;line-height:1.5}
.sfb::backdrop{background:rgba(0,0,0,.5)}
.sfb h2{margin:0 0 16px;font-size:22px;line-height:1.25;color:inherit}
.sfb label{display:block;margin:0 0 4px;font-weight:600}
.sfb textarea,.sfb input{display:block;width:100%;margin:0 0 16px;padding:10px;border:1px solid #767069;border-radius:6px;background:#fff;color:#26221f;font-size:16px}
.sfb p{margin:0 0 16px}
.sfb p:empty{display:none}
.sfb-error{color:#a3200d}
.sfb-actions{display:flex;flex-wrap:wrap;gap:10px}
.sfb .sfb-trap{position:absolute;left:-9999px}
.sfb [hidden]{display:none}
@media print{.sfb-open{display:none}}
</style>
<button type="button" class="sfb-open" aria-haspopup="dialog">Report a problem</button>
<dialog class="sfb" aria-labelledby="sfb-title">
	<h2 id="sfb-title">Report a problem</h2>
	<form>
		<label for="sfb-message">What went wrong?</label>
		<textarea id="sfb-message" name="message" rows="5" maxlength="<?php echo (int) SFB_MAX_LENGTH; ?>" required></textarea>
		<label for="sfb-email">Your email (optional, if you’d like a reply)</label>
		<input id="sfb-email" name="email" type="email" autocomplete="email">
		<div class="sfb-trap" aria-hidden="true"><label>Leave this blank <input name="website" tabindex="-1" autocomplete="off"></label></div>
		<p>We’ll also receive the address of this page.</p>
		<p class="sfb-error" role="alert"></p>
		<div class="sfb-actions"><button type="submit">Send report</button><button type="button" class="sfb-close">Cancel</button></div>
	</form>
	<div class="sfb-done" hidden><p tabindex="-1">Thank you. Your report has been sent.</p><button type="button" class="sfb-close">Close</button></div>
</dialog>
<script>
(function () {
	var endpoint = <?php echo wp_json_encode( rest_url( 'site-feedback/v1/reports' ), JSON_HEX_TAG ); ?>;
	var dialog = document.querySelector('dialog.sfb');
	var form = dialog.querySelector('form');
	var done = dialog.querySelector('.sfb-done');
	var error = dialog.querySelector('.sfb-error');
	var send = form.querySelector('[type=submit]');

	document.querySelector('.sfb-open').addEventListener('click', function () {
		form.hidden = false;
		done.hidden = true;
		error.textContent = '';
		dialog.showModal();
	});
	dialog.querySelectorAll('.sfb-close').forEach(function (button) {
		button.addEventListener('click', function () { dialog.close(); });
	});
	form.addEventListener('submit', async function (event) {
		event.preventDefault();
		if (send.disabled) return;
		var data = new FormData(form);
		data.append('page', location.href);
		error.textContent = '';
		send.disabled = true;
		send.textContent = 'Sending…';
		try {
			var response = await fetch(endpoint, { method: 'POST', body: data });
			var result = await response.json().catch(function () { return {}; });
			if (!response.ok || !result.ok) {
				error.textContent = String(result.code || '').indexOf('sfb_') === 0 ? result.message : 'Sorry, that did not send. Please try again.';
				return;
			}
			form.reset();
			form.hidden = true;
			done.hidden = false;
			done.querySelector('p').focus();
		} catch (e) {
			error.textContent = 'Sorry, that did not send. Check your connection and try again.';
		} finally {
			send.disabled = false;
			send.textContent = 'Send report';
		}
	});
})();
</script>
	<?php
} );
