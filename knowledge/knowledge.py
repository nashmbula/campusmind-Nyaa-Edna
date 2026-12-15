facts = [
    ("is_a", "Main Gate", "Entrance"),
    ("is_a", "Administration Block", "OfficeBuilding"),
    ("is_a", "Library", "AcademicSpace"),
    ("is_a", "Science Lab", "AcademicSpace"),
    ("is_a", "Student Affairs", "ServiceOffice"),
    ("is_a", "Cafeteria", "FoodService"),

    ("offers", "Main Gate", "CampusAccess"),
    ("offers", "Administration Block", "Administration"),
    ("offers", "Library", "Study"),
    ("offers", "Science Lab", "Experiments"),
    ("offers", "Student Affairs", "StudentSupport"),
    ("offers", "Cafeteria", "Meals"),

    ("entry_point_for", "Main Gate", "Campus"),
    ("manages", "Administration Block", "FeePayments"),
    ("manages", "Student Affairs", "StudentWelfare"),
] 