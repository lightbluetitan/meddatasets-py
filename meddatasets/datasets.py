"""
Datasets registry for meddatasets.
"""

DATASETS = {
    "survey_lung_cancer": {
        "filename": "survey_lung_cancer.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/mysarahmadbhat/lung-cancer", 
        "license": "CC0: Public Domain",
        "description": "Lung Cancer dataset containing survey-based health and lifestyle variables."
    },

    "breast_cancer": {
        "filename": "Breast_cancer_dataset.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/wasiqaliyasir/breast-cancer-dataset",
        "license": "Apache 2.0",
        "description": "Breast Cancer dataset derived from the Breast Cancer Wisconsin (Diagnostic) dataset."
    },

    "smoking_cancer_risk": {
        "filename": "smoking_cancer_dataset.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/khushikyad001/smoking-and-cancer-risk-analysis",
        "license": "MIT",
        "description": "Smoking and cancer risk analysis dataset."
    },

    "nz_cancer_patients": {
        "filename": "NZ_Cancer_Patients.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/ak0212/new-zealand-cancer-patients-dataset",
        "license": "MIT",
        "description": "Dataset of cancer patients from New Zealand."
    },

    "covid_worldwide": {
        "filename": "covid_worldwide.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/themrityunjaypathak/covid-cases-and-deaths-worldwide", 
        "license": "CC0: Public Domain",
        "description": "Dataset containing COVID-19 cases and deaths worldwide."
    },

    "cardiovascular_risk": {
        "filename": "cardiovascular_risk_dataset.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/vishardmehta/heart-risk-progression-dataset",
        "license": "CC0: Public Domain",
        "description": "Synthetic patient cardiovascular health metrics dataset."
    },

    "water_pollution_disease": {
        "filename": "water_pollution_disease.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/khushikyad001/water-pollution-and-disease",
        "license": "MIT",
        "description": "Dataset containing data on water pollution and its impact on public health."
    },

    "thyroid_disease": {
        "filename": "thyroidDF.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/emmanuelfwerr/thyroid-disease-data",
        "license": "CC0: Public Domain",
        "description": "Dataset containing patient demographics and blood test results for thyroid disease diagnosis."
    },

    "drug_spending": {
        "filename": "data_csv.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/tunguz/pharmaceutical-drug-spending-by-countries",
        "license": "CC0: Public Domain",
        "description": "Dataset containing pharmaceutical drug spending data across countries."
    },

    "hospital_patients": {
        "filename": "patients.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/jaderz/hospital-beds-management",
        "license": "CC0: Public Domain",
        "description": "Dataset containing synthetic patient records simulating hospital admissions over a full year."
    },

    "hospital_services_weekly": {
        "filename": "services_weekly.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/jaderz/hospital-beds-management",
        "license": "CC0: Public Domain",
        "description": "Dataset containing synthetic weekly aggregated data per hospital service over a full year."
    },

    "hospital_staff": {
        "filename": "staff.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/jaderz/hospital-beds-management",
        "license": "CC0: Public Domain",
        "description": "Dataset containing synthetic hospital staff records for a medium-sized hospital."
    },

    "hospital_staff_schedule": {
        "filename": "staff_schedule.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/jaderz/hospital-beds-management",
        "license": "CC0: Public Domain",
        "description": "Dataset containing synthetic weekly staff presence records for a medium-sized hospital."
    },

    "diabetes_diagnostic": {
        "filename": "diabetes.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/mathchi/diabetes-data-set",
        "license": "CC0: Public Domain",
        "description": "Dataset containing diagnostic medical measurements for predicting diabetes in Pima Indian women aged 21 years or older."
    },

    "stress_level": {
        "filename": "StressLevelDataset.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/rxnach/student-stress-factors-a-comprehensive-analysis",
        "license": "Apache 2.0",
        "description": "Dataset on student stress factors, including psychological aspects such as anxiety, self-esteem, and academic pressures."
    },

    "life_expectancy": {
        "filename": "life_expectancy_data.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/maryalebron/life-expectancy-data",
        "license": "CC0: Public Domain",
        "description": "Life Expectancy dataset containing country-level data by year, including life expectancy by gender and adult mortality."
    },

    "sleep_health": {
        "filename": "Sleep_health_and_lifestyle_dataset.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/uom190346a/sleep-health-and-lifestyle-dataset",
        "license": "CC0: Public Domain",
        "description": "Sleep and lifestyle dataset with health, activity, and sleep-related variables."
    },

    "tbi_age": {
        "filename": "tbi_age.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/jessemostipak/traumatic-brain-injury-tbi",
        "license": "CC0: Public Domain",
        "description": "TBI Age dataset with estimated traumatic brain injury (TBI) cases by age group."
    },

    "tbi_military": {
        "filename": "tbi_military.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/jessemostipak/traumatic-brain-injury-tbi",
        "license": "CC0: Public Domain",
        "description": "TBI Military dataset with diagnosed cases by traumatic brain injury (TBI) severity, type, military branch, service status, and year of observation."
    },

    "bone_tumor": {
        "filename": "bone_tumor_dataset.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/antimoni/bone-tumor",
        "license": "CC0: Public Domain",
        "description": "Dataset containing bone tumor cases from the Memorial Sloan Kettering Cancer Center."
    },

    "smoking_health": {
        "filename": "smoking_health_data_final.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/jaceprater/smokers-health-data",
        "license": "MIT",
        "description": "Dataset containing health-related variables associated with smoking."

    },

    "hypertension_risk": {
        "filename": "hypertension_dataset.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/miadul/hypertension-risk-prediction-dataset",
        "license": "Apache 2.0",
        "description": "Dataset containing clinical variables for hypertension risk prediction."     

    },

    "nfl_concussion_injuries": {
        "filename": "concussion_Injuries_ 2012_2014.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/rishidamarla/concussions-in-the-nfl-20122014",
        "license": "CC0: Public Domain",
        "description": "Dataset containing concussion injuries in the NFL from 2012-2014."     

    },

    "food_nutrition": {
        "filename": "nutrients_csvfile.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/niharika41298/nutrition-details-for-most-common-foods",
        "license": "CC0: Public Domain",
        "description": "Food nutrition dataset containing nutritional values for commonly consumed foods."     

    },

   "us_health_insurance": {
        "filename": "insurance.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/teertha/ushealthinsurancedataset",
        "license": "CC0: Public Domain",
        "description": "Dataset of US health insurance data."     

    },

    "human_glaucoma": {
        "filename": "ds_whole.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/gchan357/human-glaucoma",
        "license": "MIT",
        "description": "Dataset containing patient age, ocular pressure, and eye side for glaucoma diagnosis."     

    },

   "us_polio_cases": {
        "filename": "usa-polio-cases.csv",
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/sansuthi/usa-polio-cases-and-deaths",
        "license": "CC0: Public Domain",
        "description": "Dataset containing polio cases and deaths in the United States from 1910-2019."     

    }

    

}

__all__ = ["DATASETS"]
