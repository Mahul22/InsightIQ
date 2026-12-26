import json
import numpy as np
import pandas as pd
import plotly.express as px

MAX_CATEGORIES = 10
MAX_CHARTS = 12

def profile_dataframe(df: pd.DataFrame, filename: str) -> dict:
    numeric_cols = df.select_dtypes(include=np.number).columns.tolist()
    categorical_cols = df.select_dtypes(include=["object", "category", "bool"]).columns.tolist()

    missing = df.isna().sum()
    column_profile = []
    for col in df.columns:
        column_profile.append({
            "name": str(col),
            "dtype": str(df[col].dtype),
            "missing": int(missing[col]),
            "missing_percent": round(float(df[col].isna().mean() * 100), 2),
            "unique": int(df[col].nunique(dropna=True)),
        })

    numeric_summary = {}
    if numeric_cols:
        numeric_summary = json.loads(
            df[numeric_cols].describe().round(3).to_json()
        )

    categorical_top = {}
    for col in categorical_cols[:20]:
        categorical_top[str(col)] = {
            str(k): int(v)
            for k, v in df[col].astype("string").value_counts().head(5).items()
        }

    correlations = {}
    if len(numeric_cols) >= 2:
        correlations = json.loads(df[numeric_cols].corr().round(3).to_json())

    profile = {
        "filename": filename,
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "duplicate_rows": int(df.duplicated().sum()),
        "numeric_column_count": len(numeric_cols),
        "categorical_column_count": len(categorical_cols),
        "columns_profile": column_profile,
        "numeric_summary": numeric_summary,
        "categorical_top_values": categorical_top,
        "correlations": correlations,
    }
    return profile

def build_charts(df: pd.DataFrame) -> list[dict]:
    charts = []
    numeric_cols = df.select_dtypes(include=np.number).columns.tolist()
    categorical_cols = df.select_dtypes(include=["object", "category", "bool"]).columns.tolist()

    missing = df.isna().sum()
    missing = missing[missing > 0].sort_values(ascending=False)
    if not missing.empty:
        fig = px.bar(
            x=missing.index.astype(str), y=missing.values,
            title="Missing values by column",
            labels={"x": "Column", "y": "Missing records"},
        )
        charts.append({
            "title": "Missing values",
            "figure": json.loads(fig.to_json()),
        })

    for col in numeric_cols[:4]:
        sample = df[col].dropna()
        if len(sample):
            fig = px.histogram(sample, x=col, marginal="box", title=f"Distribution of {col}")
            charts.append({
                "title": f"Distribution: {col}",
                "figure": json.loads(fig.to_json()),
            })

    for col in categorical_cols[:4]:
        counts = df[col].astype("string").fillna("(missing)").value_counts().head(MAX_CATEGORIES)
        chart_df = counts.rename_axis("Category").reset_index(name="Count")
        fig = px.bar(chart_df, x="Category", y="Count", title=f"Top categories: {col}")
        charts.append({
            "title": f"Top categories: {col}",
            "figure": json.loads(fig.to_json()),
        })

        if df[col].nunique(dropna=True) <= 8 and df[col].nunique(dropna=True) > 1:
            pie = px.pie(
                chart_df,
                names="Category",
                values="Count",
                title=f"Composition: {col}",
                hole=0.35,
            )
            charts.append({
                "title": f"Composition: {col}",
                "figure": json.loads(pie.to_json()),
            })

    if len(numeric_cols) >= 2:
        corr = df[numeric_cols].corr()
        heat = px.imshow(
            corr,
            text_auto=".2f",
            title="Numerical correlation heatmap",
            aspect="auto",
        )
        charts.append({
            "title": "Correlation heatmap",
            "figure": json.loads(heat.to_json()),
        })

    return charts[:MAX_CHARTS]
