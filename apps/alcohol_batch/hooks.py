from . import __version__ as app_version

app_name = "alcohol_batch"
app_title = "Alcohol Batch Production"
app_publisher = "devancormick"
app_description = "Mobile-first ERPNext solution for alcohol batch production"
app_email = "devancormick@users.noreply.github.com"
app_license = "private"

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/alcohol_batch/css/alcohol_batch.css"
# app_include_js = "/assets/alcohol_batch/js/alcohol_batch.js"

# include js, css files in header of web template
# web_include_css = "/assets/alcohol_batch/css/alcohol_batch.css"
# web_include_js = "/assets/alcohol_batch/js/alcohol_batch.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "alcohol_batch/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "doctype_file.js"}
# webform_include_css = {"doctype": "doctype_file.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
#	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
#	"methods": "alcohol_batch.utils.jinja_methods",
#	"filters": "alcohol_batch.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "alcohol_batch.install.before_install"
# after_install = "alcohol_batch.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "alcohol_batch.uninstall.before_uninstall"
# after_uninstall = "alcohol_batch.uninstall.after_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "alcohol_batch.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
#	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
#	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
#	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
#	"*": {
#		"on_update": "method",
#		"on_cancel": "method",
#		"on_trash": "method"
#	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
#	"all": [
#		"alcohol_batch.tasks.all"
#	],
#	"daily": [
#		"alcohol_batch.tasks.daily"
#	],
#	"hourly": [
#		"alcohol_batch.tasks.hourly"
#	],
#	"weekly": [
#		"alcohol_batch.tasks.weekly"
#	],
#	"monthly": [
#		"alcohol_batch.tasks.monthly"
#	],
# }

# Testing
# -------

# before_tests = "alcohol_batch.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
#	"frappe.desk.doctype.event.event.get_events": "alcohol_batch.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
#	"Task": "alcohol_batch.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore linked doctypes from being automatically cancelled
#
# ignore_links_on_cancel = ["Payment Entry", "Journal Entry"]

# Request Events
# --------------
# before_request = ["alcohol_batch.utils.before_request"]
# after_request = ["alcohol_batch.utils.after_request"]

# Job Events
# ----------
# before_job = ["alcohol_batch.utils.before_job"]
# after_job = ["alcohol_batch.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
#	{
#		"doctype": "{doctype_1}",
#		"filter_by": "{filter_by}",
#		"redact_fields": ["{field_1}", "{field_2}"],
#		"partial": 1,
#	},
#	{
#		"doctype": "{doctype_2}",
#		"filter_by": "{filter_by}",
#		"redact_fields": ["{field_1}", "{field_2}"],
#		"partial": 1,
#	},
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
#	"alcohol_batch.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
#	"Logging DocType Name": 30  # days to retain logs
# }
