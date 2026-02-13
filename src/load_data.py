"""
Script pour charger le dataset CICIDS2017
"""

import pandas as pd
import os
import glob


def get_cicids_files():
    """Liste tous les fichiers CSV CICIDS2017"""
    data_path = 'C:/Users/hibab/ids-mlops-project/data/raw'
    csv_files = glob.glob(os.path.join(data_path, '*.csv'))

    print(f"📁 Nombre de fichiers trouvés : {len(csv_files)}\n")

    for i, file in enumerate(csv_files, 1):
        file_name = os.path.basename(file)
        size_mb = os.path.getsize(file) / (1024 * 1024)
        print(f"  {i}. {file_name:<60} ({size_mb:.1f} MB)")

    return csv_files


def load_single_file(file_path):
    """Charge un seul fichier CSV"""
    print(f"\n📖 Chargement de : {os.path.basename(file_path)}")
    print("⏳ Patientez quelques secondes...\n")

    # Charger avec encoding latin1 (important pour CICIDS2017)
    df = pd.read_csv(file_path, encoding='latin1')

    print(f"✅ Fichier chargé avec succès !")
    print(f"📊 Dimensions : {df.shape[0]:,} lignes × {df.shape[1]} colonnes\n")

    return df


def explore_data(df):
    """Explorer rapidement les données"""

    print("=" * 80)
    print("📋 APERÇU DES DONNÉES")
    print("=" * 80)
    print(df.head())

    print("\n" + "=" * 80)
    print("📝 INFORMATIONS SUR LES COLONNES")
    print("=" * 80)
    print(f"Nombre total de colonnes : {len(df.columns)}\n")

    for i, col in enumerate(df.columns, 1):
        print(f"  {i:2d}. {col}")

    print("\n" + "=" * 80)
    print("🎯 DISTRIBUTION DES LABELS")
    print("=" * 80)

    # Trouver la colonne label (peut avoir un espace devant)
    label_cols = [col for col in df.columns if 'label' in col.lower()]

    if label_cols:
        label_col = label_cols[0]
        print(f"Colonne label : '{label_col}'\n")
        print(df[label_col].value_counts())

        # Créer colonne binaire
        df['is_attack'] = df[label_col].apply(
            lambda x: 0 if 'BENIGN' in str(x).upper() else 1
        )

        print(f"\n📊 Ratio d'attaques : {df['is_attack'].mean() * 100:.2f}%")

    print("\n" + "=" * 80)
    print("⚠️  QUALITÉ DES DONNÉES")
    print("=" * 80)

    # Valeurs manquantes
    missing = df.isnull().sum().sum()
    print(f"Valeurs manquantes : {missing:,}")

    # Doublons
    duplicates = df.duplicated().sum()
    print(f"Doublons : {duplicates:,}")

    # Types de données
    print(f"\nTypes de colonnes :")
    print(df.dtypes.value_counts())

    return df


def main():
    """Fonction principale"""

    print("\n")
    print("╔" + "=" * 78 + "╗")
    print("║" + " " * 20 + "CHARGEMENT DATASET CICIDS2017" + " " * 29 + "║")
    print("╚" + "=" * 78 + "╝")
    print()

    # 1. Lister les fichiers
    csv_files = get_cicids_files()

    if not csv_files:
        print("❌ Aucun fichier CSV trouvé dans data/raw/")
        print("   Veuillez placer les fichiers CICIDS2017 dans ce dossier.")
        return None

    # 2. Charger le premier fichier
    df = load_single_file(csv_files[0])

    # 3. Explorer les données
    df = explore_data(df)

    print("\n" + "=" * 80)
    print("✅ EXPLORATION TERMINÉE")
    print("=" * 80)
    print()

    return df


if __name__ == "__main__":
    df = main()