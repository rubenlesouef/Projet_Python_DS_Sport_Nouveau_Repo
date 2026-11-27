import pandas as pd


def nettoyer_code_str(s: pd.Series, strip_leading_zero: bool = False) -> pd.Series:
    out = (
        s.astype("string")
        .str.strip()
        .replace({"": pd.NA, "nan": pd.NA, "NaN": pd.NA, "None": pd.NA, "NONE": pd.NA, "<NA>": pd.NA})
        .str.replace(r"\.0$", "", regex=True)
    )
    if strip_leading_zero:
        out = out.str.lstrip("0").replace({"": pd.NA})
    return out

def formater_departement_clean(s: pd.Series) -> pd.Series:
    dep = (
        s.astype("string")
        .str.strip()
        .str.upper()
        .replace({"": pd.NA, "NAN": pd.NA, "NONE": pd.NA, "<NA>": pd.NA})
        .str.replace(r"\.0$", "", regex=True)
    )
    # Ajoute un 0 devant uniquement les codes métropolitains à 1 chiffre (ex: "1" -> "01")
    masque_1_chiffre = dep.str.fullmatch(r"\d", na=False)
    dep = dep.where(~masque_1_chiffre, "0" + dep)
    return dep


# Fonction pour nettoyer les series base 100
def nettoyer_df_base100(df_b100: pd.DataFrame) -> pd.DataFrame:
    out = df_b100.copy()
    out["annee"] = pd.to_numeric(out["annee"], errors="coerce").astype("Int64")
    out["zone"] = out["zone"].astype("string").str.strip()
    out["licences"] = pd.to_numeric(out["licences"], errors="coerce")
    out["indice_base_100"] = pd.to_numeric(out["indice_base_100"], errors="coerce")
    out = out.dropna(subset=["annee", "zone", "licences", "indice_base_100"]).copy()
    out["annee"] = out["annee"].astype(int)
    return out.sort_values(["zone", "annee"]).reset_index(drop=True)