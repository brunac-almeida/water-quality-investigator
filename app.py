import streamlit as st
import pandas as pd


def load_data() -> pd.DataFrame:
    """Load water quality data from CSV."""
    return pd.read_csv("water_data.csv")


def main() -> None:
    st.set_page_config(page_title="Water Quality Inspector", layout="wide")
    st.title("Water Quality Inspector")

    data = load_data()

    locations = data["Location"].unique().tolist()
    selected_locations = st.sidebar.multiselect(
        "Location",
        options=locations,
        default=locations,
        help="Choose one or more locations to view.",
    )
    data = data[data["Location"].isin(selected_locations)] if selected_locations else data

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Average pH", f"{data['pH'].mean():.2f}")
    with col2:
        st.metric("Max Turbidity", f"{data['Turbidity_NTU'].max():.2f} NTU")
    with col3:
        lead_val = f"{data['Lead_ppb'].mean():.2f} ppb" if "Lead_ppb" in data.columns else "N/A (no data)"
        st.metric("Average Lead", lead_val)

    out_of_range = (data["pH"] < 6.5) | (data["pH"] > 8.5)
    if out_of_range.any():
        n = out_of_range.sum()
        st.markdown(
            f'<p style="color: red; font-weight: bold;">⚠ pH out of range: {n} reading(s) below 6.5 or above 8.5.</p>',
            unsafe_allow_html=True,
        )

    st.subheader("Turbidity by Location")
    turbidity_by_location = data.groupby("Location")["Turbidity_NTU"].mean()
    st.bar_chart(turbidity_by_location)

    st.subheader("Raw Water Quality Data")
    st.dataframe(data, use_container_width=True)


if __name__ == "__main__":
    main()
