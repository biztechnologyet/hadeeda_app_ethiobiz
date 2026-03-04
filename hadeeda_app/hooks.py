from . import __version__ as app_version

app_name = "hadeeda_app"
app_title = "Hadeeda App"
app_publisher = "EthioBiz"
app_description = "Hadeeda AI Assistant & Chat Widget"
app_email = "admin@ethiobiz.et"
app_license = "MIT"

# Includes in <head>
# ------------------

# CSS included in desk (backend)
app_include_css = [
    "/assets/hadeeda_app/css/hadeeda_widget.css"
]

# JS included in desk (backend)
app_include_js = [
    "/assets/hadeeda_app/js/hadeeda_widget.js"
]

# CSS for website (frontend/portal)
web_include_css = [
    "/assets/hadeeda_app/css/hadeeda_widget.css"
]

# JS for website (frontend/portal)
web_include_js = [
    "/assets/hadeeda_app/js/hadeeda_widget.js"
]

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# Website User Home Page (by Role)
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
# 	"methods": "hadeeda_app.utils.jinja_methods",
# 	"filters": "hadeeda_app.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "hadeeda_app.install.before_install"
# after_install = "hadeeda_app.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "hadeeda_app.uninstall.before_uninstall"
# after_uninstall = "hadeeda_app.uninstall.after_uninstall"

# Integration Cleanup
# -------------------
# to clean up dependencies/integrations with other apps
# before_app_uninstall = "hadeeda_app.utils.before_app_uninstall"
# after_app_uninstall = "hadeeda_app.utils.after_app_uninstall"
