app_name = "hr_recruitment"
app_title = "hr recruitment"
app_publisher = "it"
app_description = "customization of recruitment"
app_email = "it@gmail.com"
app_license = "mit"





fixtures = [

    {
        "doctype": "Custom Field",
        "filters": [
            ["is_system_generated", "=", 0]
        ]
    },
    "Workflow",
    "Workflow State",
    "Workflow Action",
    "DocPerm",
    "Property Setter",
    "Client Script",
    "Server Script",

    {
        "doctype": "DocType",
        "filters": [
            ["name", "in", [
                "Committee Question",
                "Interview Questions",
                "Applicant Qualification",
                "HR1",
                "Interview Detail"
            ]]
        ]
    },

    {
        "doctype": "Role",
        "filters": [
            ["name", "in", [
                "Section Head",
                "Department Manager"
            ]]
        ]
    }

]                                                                                    

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "hr_recruitment",
# 		"logo": "/assets/hr_recruitment/logo.png",
# 		"title": "hr recruitment",
# 		"route": "/hr_recruitment",
# 		"has_permission": "hr_recruitment.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/hr_recruitment/css/hr_recruitment.css"
# app_include_js = "/assets/hr_recruitment/js/hr_recruitment.js"

# include js, css files in header of web template
# web_include_css = "/assets/hr_recruitment/css/hr_recruitment.css"
# web_include_js = "/assets/hr_recruitment/js/hr_recruitment.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "hr_recruitment/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "hr_recruitment/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "hr_recruitment.utils.jinja_methods",
# 	"filters": "hr_recruitment.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "hr_recruitment.install.before_install"
# after_install = "hr_recruitment.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "hr_recruitment.uninstall.before_uninstall"
# after_uninstall = "hr_recruitment.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "hr_recruitment.utils.before_app_install"
# after_app_install = "hr_recruitment.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "hr_recruitment.utils.before_app_uninstall"
# after_app_uninstall = "hr_recruitment.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "hr_recruitment.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"hr_recruitment.tasks.all"
# 	],
# 	"daily": [
# 		"hr_recruitment.tasks.daily"
# 	],
# 	"hourly": [
# 		"hr_recruitment.tasks.hourly"
# 	],
# 	"weekly": [
# 		"hr_recruitment.tasks.weekly"
# 	],
# 	"monthly": [
# 		"hr_recruitment.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "hr_recruitment.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "hr_recruitment.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "hr_recruitment.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["hr_recruitment.utils.before_request"]
# after_request = ["hr_recruitment.utils.after_request"]

# Job Events
# ----------
# before_job = ["hr_recruitment.utils.before_job"]
# after_job = ["hr_recruitment.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"hr_recruitment.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

