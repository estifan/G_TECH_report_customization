frappe.query_reports["Project Completion"] = {
    "filters": [
        {
            fieldname: "status",
            label: __("Project Status"),
            fieldtype: "Select",
            options: ["", "Open", "Completed", "Cancelled"],
            default: "",
        },
        {
            fieldname: "project",
            label: __("Project"),
            fieldtype: "Link",
            options: "Project",
        },
        {
            fieldname: "min_percent",
            label: __("Min Completion %"),
            fieldtype: "Float",
            default: "",
            reqd: 0
        },
        {
            fieldname: "max_percent",
            label: __("Max Completion %"),
            fieldtype: "Float",
            default: "",
            reqd: 0
        },
        {
            fieldname: "from_date",
            label: __("Start Date (From)"),
            fieldtype: "Date",
        },
        {
            fieldname: "to_date",
            label: __("End Date (To)"),
            fieldtype: "Date",
        },
    ],
};
