# =============================
# Paramètres EXACTS du notebook
# =============================

DATA_PATH = "Data/MyUber1_ndhifa TOOL TOOL.xlsx"
NROWS = 500

# Features utilisées pour le clustering
FEATURES = [
    'Avg CTAT',
    'Booking Value',
    'Driver Ratings',
    'Customer Rating',
    'VehicleType_ENCODED',
    'BookingStatus_ENCODED',
    'Pickup_ENCODED',
    'Drop_ENCODED'
]

# KMeans
KMEANS_K = 4
RANDOM_STATE = 42

# DBSCAN
DBSCAN_EPS = 0.5
DBSCAN_MIN_SAMPLES = 5

# Clusters analysés
CLUSTERS_TO_ANALYZE = ['1_0', '3_0']
