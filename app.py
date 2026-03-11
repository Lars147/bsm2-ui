import io
import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

from bsm2_python import BSM2OL

st.set_page_config(page_title="BSM2 Simulator", page_icon="🧪", layout="wide")

st.title("🧪 BSM2 Simulator (No-Code)")
st.caption("Einfach Parameter setzen, Simulation starten, KPI + Verläufe ansehen.")

with st.sidebar:
    st.header("Simulation")
    end_days = st.slider("Simulationsdauer (Tage)", min_value=5, max_value=120, value=30, step=5)
    eval_days = st.slider("Evaluationsfenster (letzte Tage)", min_value=1, max_value=min(30, end_days), value=min(5, end_days))
    run = st.button("Simulation starten", type="primary")

if "result" not in st.session_state:
    st.session_state.result = None

if run:
    with st.spinner("Simulation läuft…"):
        model = BSM2OL(endtime=float(end_days), evaltime=int(eval_days))
        model.simulate(plot=False, export=False)
        perf = model.get_final_performance()

        # time series (effluent)
        cols = [
            "SI","SS","XI","XS","XBH","XBA","XP","SO","SNO","SNH","SND","XND",
            "SALK","TSS","Q","TEMP","SD1","SD2","SD3","XD4","XD5"
        ]
        df_eff = pd.DataFrame(model.y_eff_all, columns=cols)
        df_eff.insert(0, "time_d", model.simtime)

        st.session_state.result = {
            "perf": {
                "IQI": perf[0],
                "EQI": perf[1],
                "SludgeProduction": perf[2],
                "AerationEnergy": perf[12],
                "OCI": perf[-1],
            },
            "effluent": df_eff,
        }

res = st.session_state.result
if res is None:
    st.info("Setze links die Parameter und starte die Simulation.")
else:
    p = res["perf"]
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("IQI", f"{p['IQI']:.2f}")
    c2.metric("EQI", f"{p['EQI']:.2f}")
    c3.metric("Schlammprod.", f"{p['SludgeProduction']:.2f}")
    c4.metric("Belüftungsenergie", f"{p['AerationEnergy']:.2f}")
    c5.metric("OCI", f"{p['OCI']:.2f}")

    st.subheader("Effluent-Verläufe")
    df = res["effluent"]
    selectable = ["SNH", "SNO", "SO", "TSS", "Q", "TEMP"]
    selected = st.multiselect("Parameter", selectable, default=["SNH", "SNO", "SO"])

    fig, ax = plt.subplots(figsize=(10, 4))
    for col in selected:
        ax.plot(df["time_d"], df[col], label=col)
    ax.set_xlabel("Zeit [d]")
    ax.set_ylabel("Konzentration / Wert")
    ax.grid(True, alpha=0.3)
    ax.legend()
    st.pyplot(fig, clear_figure=True)

    st.subheader("Download")
    csv_bytes = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Effluent CSV herunterladen",
        data=csv_bytes,
        file_name="bsm2_effluent.csv",
        mime="text/csv",
    )
