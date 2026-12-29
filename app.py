from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="Penguin | Kepulauan Palmer", page_icon="🐧")


@st.cache_resource
def muat_model():
    return joblib.load(ROOT / "model/penguin.joblib")


model = muat_model()
data = pd.read_csv(ROOT / "data/penguins.csv")
st.markdown("""
<style>
.stMainBlockContainer {padding-top:3.7rem;max-width:850px}
.kutub {position:relative;background:#10394b;color:white;border-radius:20px;
 padding:28px;overflow:hidden}
.kutub h1{color:white;font-size:clamp(25px,4vw,36px);padding:10px 0}
.kutub small,.hasil small{letter-spacing:2px;font-weight:700;font-size:11px}
.kutub small{color:#88e4d2}
.kutub p{max-width:64%;margin:0;color:#dcebf1;line-height:1.5}
.kutub svg{position:absolute;right:0;bottom:0;width:32%}
.hasil{padding:18px 24px;border-radius:14px;background:#d9f2eb;color:#075951}
.hasil strong{display:block;font-size:30px}
[data-testid=stForm]{background:white;border-radius:16px;padding:22px}
@media(max-width:600px){.kutub{padding:18px}.kutub p{font-size:14px}.kutub svg{width:36%}}
</style>
<div class="kutub">
<small>ANTARKTIKA &nbsp; / &nbsp; KEPULAUAN PALMER</small>
<h1>Kenali spesies penguin</h1>
<p>Gunakan empat ukuran tubuh untuk membedakan Adelie, Chinstrap, dan Gentoo.</p>
<svg viewBox="0 0 260 192" aria-hidden="true">
<circle cx="174" cy="73" r="58" fill="#ffbc69"/>
<path fill="#488896" d="M0 171L70 82 102 119 145 62 189 120 232 86 260 115V192H0Z"/>
<path fill="#b8e5ea" d="M48 110L70 82 94 110 70 100Z M112 106L145 62 176 103 143 90Z"/>
<path fill="#e1f6f5" d="M0 192L82 155 185 164 260 144V192Z"/>
<ellipse cx="150" cy="171" rx="64" ry="6" fill="#9ed2db"/>
<path fill="#ff923e" d="M128 161L105 171H160L150 158Z"/>
<path fill="#092637" d="M112 80Q112 36 146 42C185 47 167 106 195 160L174 154Q163 177 123 164Q90 149 112 80"/>
<path fill="white" d="M117 77C148 88 164 151 141 166Q85 164 117 77"/>
<path fill="#ff993f" d="M113 65L88 75 114 78Z"/>
<circle cx="128" cy="61" r="6" fill="white"/><circle cx="127" cy="61" r="3"/>
<path fill="#214555" d="M149 91Q170 92 181 144Q151 128 149 91"/>
</svg></div>
""", unsafe_allow_html=True)

prediksi, eksplorasi = st.tabs(["Prediksi spesies", "Eksplorasi data"])
with prediksi:
    with st.form("ukur"):
        kiri, kanan = st.columns(2)
        panjang = kiri.number_input("Panjang paruh (mm)", 32.1, 59.6, 39.1, 0.1, format="%.1f")
        dalam = kanan.number_input("Kedalaman paruh (mm)", 13.1, 21.5, 18.7, 0.1, format="%.1f")
        sirip = kiri.number_input("Panjang sirip (mm)", 172, 231, 181)
        massa = kanan.number_input("Massa tubuh (g)", 2700, 6300, 3750, 25)
        kirim = st.form_submit_button("Prediksi spesies", type="primary", width="stretch")
    if kirim:
        baris = pd.DataFrame([[panjang, dalam, sirip, massa]], columns=model.feature_names_in_)
        nama = model.predict(baris)[0]
        skor = model.predict_proba(baris)[0].max()
        st.html(f"""<div class="hasil"><small>HASIL PREDIKSI</small>
            <strong>{nama}</strong>Probabilitas menurut model: {skor:.1%}</div>""")
        st.caption(f"Paruh {panjang} × {dalam} mm · Sirip {sirip} mm · Massa {massa} g")
    else:
        st.caption("Coba nilai awal, lalu bandingkan dengan paruh 47,5 × 15 mm, sirip 217 mm dan massa 5.075 g.")
with eksplorasi:
    st.subheader("Jumlah pengamatan per spesies")
    jumlah = data.groupby("species").size().rename("Jumlah")
    st.bar_chart(jumlah, color="#087873", height=255, x_label="Spesies", y_label="Pengamatan")
    st.write("Dari 344 pengamatan, Adelie paling banyak (152), diikuti Gentoo (124) dan Chinstrap (68).")
    st.subheader("Rata-rata ukuran tubuh")
    tabel = data.groupby("species")[list(model.feature_names_in_)].mean()
    tabel.columns = ["Panjang paruh (mm)", "Kedalaman (mm)", "Sirip (mm)", "Massa (g)"]
    st.table(tabel.rename_axis("Spesies").style.format("{:.1f}"))
    st.write("Gentoo rata-rata memiliki sirip terpanjang dan tubuh terberat. Paruh Adelie paling pendek.")

st.caption("Sumber: [Palmer Penguins · CC0](https://allisonhorst.github.io/palmerpenguins/) · 2007–2009. "
           "Model hanya mengenali tiga spesies dan belum diuji di wilayah lain.")
