import pandas as pd

DATA_URL = (
    "https://archive.ics.uci.edu/ml/"
    "machine-learning-databases/yeast/yeast.data"
)

COLUMNS = [
    "sequence_name", "mcg", "gvh", "alm", "mit",
    "erl", "pox", "vac", "nuc", "localization_site"
]

FEATURES = [
    "mcg", "gvh", "alm", "mit",
    "erl", "pox", "vac", "nuc"
]

TARGET = "localization_site"


def load_dataset():
    """Load the original Yeast dataset."""

    df = pd.read_csv(
        DATA_URL,
        sep=r"\s+",
        names=COLUMNS
    )

    return df


def prepare_dataset(df):
    """Remove fully duplicated records."""

    df_clean = (
        df.drop_duplicates()
        .reset_index(drop=True)
    )

    return df_clean


def split_features_target(df):
    """Separate predictive features and target labels."""

    X = df[FEATURES].copy()
    y = df[TARGET].copy()

    return X, y
