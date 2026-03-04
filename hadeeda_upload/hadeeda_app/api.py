import frappe
from frappe import _

@frappe.whitelist(allow_guest=True)
def get_chat_settings():
    """
    Fetches the HADEEDA Company Settings.
    Returns logic-based webhook URL (Public vs Desk).
    """
    settings = {}
    
    # Check if user is logged in
    user = frappe.session.user
    is_guest = (user == "Guest")
    
    company = None
    
    if not is_guest:
        # Get user's default company
        employee = frappe.db.get_value("Employee", {"user_id": user}, "company")
        if employee:
            company = employee
        else:
            company = frappe.defaults.get_user_default("Company")

    if not company:
        company = frappe.defaults.get_global_default("default_company")

    if company:
        settings_doc = frappe.db.get_value("HADEEDA Company Settings", {"company": company}, 
            ["public_chat_webhook_url", "desk_chat_webhook_url", "chat_title", "chat_welcome_message", "chat_widget_visibility", "branding_theme"], 
            as_dict=True)
        
        if settings_doc:
            settings.update(settings_doc)
    
    # Determine which URL to send back
    if is_guest:
        final_url = settings.get("public_chat_webhook_url")
    else:
        final_url = settings.get("desk_chat_webhook_url")

    # Fallbacks
    if not final_url:
         final_url = "https://ethiobiz.et:8600/webhook/39fa80d3-d433-421a-afc1-fedcb9025c4c/chat"
    
    # We return just the resolved URL as 'chat_webhook_url' for the frontend to use
    settings["chat_webhook_url"] = final_url
    
    if not settings.get("chat_title"):
        settings["chat_title"] = "Hadeeda Assistant"
        
    return settings

@frappe.whitelist()
def log_interaction(session_id, input_text, output_text, interaction_type="Text"):
    frappe.logger().info(f"Hadeeda interaction: {session_id}")
    # ... logic remains same ...
    return {"status": "success"}
