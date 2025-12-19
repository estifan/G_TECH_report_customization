import frappe

def execute(filters=None):
    columns = [
        "Customer Name:Data:150",
        "Customer Type:Data:100",
        "Customer Group:Link/Customer Group:120",
        "Territory:Link/Territory:100",
        "Market Segment:Data:120",
        "Industry:Link/Industry Type:100",
        "Website:Data:150",
        "Contact Person:Data:120",
        "Mobile No:Data:120",
        "Email:Data:180"
    ]
    
    data = get_data(filters)
    
    return columns, data

def get_data(filters):
    conditions = []
    if filters.get("customer_group"):
        conditions.append(f"c.customer_group = '{filters.get('customer_group')}'")
    if filters.get("industry"):
        conditions.append(f"c.industry = '{filters.get('industry')}'")
    if filters.get("customer"):
        conditions.append(f"c.name = '{filters.get('customer')}'")
    
    condition_sql = " AND ".join(conditions)
    if condition_sql:
        condition_sql = " AND " + condition_sql
    
    query = f"""
        SELECT
            c.customer_name,
            c.customer_type,
            c.customer_group,
            c.territory,
            c.market_segment,
            c.industry,
            c.website,
            co.first_name || ' ' || co.last_name as contact_person,
            co.phone as mobile_no,
            co.email_id as email
        FROM `tabCustomer` c
        LEFT JOIN `tabDynamic Link` dl ON dl.parent = c.name AND dl.link_doctype = 'Customer'
        LEFT JOIN `tabContact` co ON co.name = dl.parentfield
        WHERE c.disabled = 0 {condition_sql}
        ORDER BY c.customer_name
    """
    
    return frappe.db.sql(query, as_dict=True)
