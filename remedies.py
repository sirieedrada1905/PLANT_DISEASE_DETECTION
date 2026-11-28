
REMEDIES = {
    "early blight": {
        "symptoms": "Brown spots and yellowing on leaves.",
        "causes": "Fungal infection.",
        "prevention": [
            "Avoid overhead watering.",
            "Maintain proper spacing between plants.",
            "Remove infected plant debris."
        ],
        "treatment": [
            "Remove severely affected leaves.",
            "Maintain good garden sanitation.",
            "Follow locally recommended disease management practices."
        ]
    },

    "late blight": {
        "symptoms": "Dark, irregular patches on leaves.",
        "causes": "Fungal-like pathogen infection.",
        "prevention": [
            "Avoid excessive moisture on leaves.",
            "Provide proper air circulation.",
            "Remove infected plant material."
        ],
        "treatment": [
            "Remove affected plant parts.",
            "Avoid watering foliage.",
            "Consult local agricultural experts for suitable treatment."
        ]
    },

    "bacterial spot": {
        "symptoms": "Small dark spots on leaves.",
        "causes": "Bacterial infection.",
        "prevention": [
            "Use healthy planting material.",
            "Avoid working with wet plants.",
            "Maintain proper plant spacing."
        ],
        "treatment": [
            "Remove heavily affected plant material.",
            "Clean gardening tools.",
            "Follow locally recommended management practices."
        ]
    },

    "mosaic virus": {
        "symptoms": "Mosaic-like light and dark green patterns on leaves.",
        "causes": "Viral infection.",
        "prevention": [
            "Use healthy seedlings.",
            "Control insect vectors.",
            "Remove infected plants to reduce spread."
        ],
        "treatment": [
            "There is no direct cure for infected plants.",
            "Remove infected plants appropriately.",
            "Use resistant varieties in future planting."
        ]
    },

    "yellow leaf curl": {
        "symptoms": "Yellowing, curling and stunted leaves.",
        "causes": "Viral infection commonly spread by whiteflies.",
        "prevention": [
            "Monitor whitefly populations.",
            "Use healthy seedlings.",
            "Choose resistant varieties."
        ],
        "treatment": [
            "Remove severely infected plants.",
            "Manage whiteflies using locally recommended methods.",
            "There is no direct cure for viral infection."
        ]
    },

    "target spot": {
        "symptoms": "Circular brown spots with target-like patterns.",
        "causes": "Fungal infection.",
        "prevention": [
            "Avoid wet foliage.",
            "Improve air circulation.",
            "Remove infected leaves."
        ],
        "treatment": [
            "Remove affected leaves.",
            "Keep the growing area clean.",
            "Seek local agricultural guidance."
        ]
    },

    "leaf mold": {
        "symptoms": "Yellow patches on upper leaves and mold underneath.",
        "causes": "Fungal infection favored by humidity.",
        "prevention": [
            "Improve ventilation.",
            "Avoid excessive humidity.",
            "Provide adequate plant spacing."
        ],
        "treatment": [
            "Remove affected leaves.",
            "Improve airflow around plants.",
            "Use locally recommended management methods."
        ]
    },

    "septoria": {
        "symptoms": "Small circular spots with dark borders.",
        "causes": "Fungal infection.",
        "prevention": [
            "Avoid overhead irrigation.",
            "Remove infected leaves.",
            "Maintain garden sanitation."
        ],
        "treatment": [
            "Remove affected foliage.",
            "Avoid splashing water onto leaves.",
            "Consult an agricultural expert if it spreads."
        ]
    },

    "spider mite": {
        "symptoms": "Tiny pale spots and fine webbing on leaves.",
        "causes": "Spider mite infestation.",
        "prevention": [
            "Inspect the underside of leaves.",
            "Maintain plant health.",
            "Monitor plants regularly."
        ],
        "treatment": [
            "Remove heavily infested leaves.",
            "Rinse leaves with water where appropriate.",
            "Encourage natural predators and seek local pest-management advice."
        ]
    }
}


def get_remedy(class_name):
    name = class_name.lower().replace("_", " ").replace("-", " ")

    if "healthy" in name:
        return {
            "symptoms": "No disease detected by the model.",
            "causes": "Not applicable.",
            "prevention": [
                "Continue regular plant monitoring.",
                "Maintain proper watering.",
                "Provide adequate sunlight."
            ],
            "treatment": [
                "No disease treatment is currently indicated."
            ]
        }

    for disease, information in REMEDIES.items():
        if disease in name:
            return information

    return {
        "symptoms": "Information is not currently available.",
        "causes": "Unknown.",
        "prevention": ["Consult a local agricultural expert."],
        "treatment": ["Further disease verification is recommended."]
    }
