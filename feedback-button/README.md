# Site Feedback Button

A WordPress plugin that puts a **Report a problem** button on every page. Each report is saved under **Feedback** in the dashboard and emailed to the site administrator, along with the page the visitor was on.

## Install
1. In WordPress, go to Plugins > Add New Plugin > Upload Plugin.
2. Choose `site-feedback-button.zip`, then install and activate it.
3. Check the **Administration Email Address** under Settings > General. Alerts go there.
4. Send yourself a test report from the live site. Check that it is under **Feedback** and that the email arrived.

Install it on each site separately. On WordPress.com, your plan must allow plugins.

If the report is saved but no email arrives, check your spam folder, then set up an SMTP plugin. Many hosts do not deliver WordPress email reliably.

Reports can include a visitor's email address, so mention the form in your privacy policy.

## Change it
Edit `site-feedback-button/site-feedback-button.php`, then rebuild the zip from this folder:

    rm site-feedback-button.zip && zip -rX site-feedback-button.zip site-feedback-button
