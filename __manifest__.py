
{
    "name": "Escola",
    "summary": "Sobreescrição do módulo WEB,",
    "version": "17.0.1.0.1",
    "category": "Website",
    "author": "Voraz Técnologia",
    "license": "LGPL-3",
    "installable": True,
    "depends": ["base", "mail"],

    'data': [
        "security/ir.model.access.csv",
        "views/student_view.xml",
        "views/professor_view.xml",
        "views/school_grades_view.xml",
        "views/school_year_view.xml",
        "views/grade_post_view.xml",
        "views/school_classes_view.xml",
        "views/class_schedule_view.xml",
        "views/menu_views.xml",
    ],
}
