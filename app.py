import streamlit as st

st.set_page_config(
    page_title="Kalkulator Harga Jual",
    page_icon="🛒"
)

st.title("🛒 Kalkulator Harga Jual Produk")

st.header("Input Data Produk")

nama_produk = st.text_input("Nama Produk")

modal = st.number_input(
    "Harga Modal (Rp)",
    min_value=0,
    value=10000,
    step=1000
)

jumlah = st.number_input(
    "Jumlah Produksi",
    min_value=1,
    value=100
)

biaya_lain = st.number_input(
    "Biaya Operasional (Rp)",
    min_value=0,
    value=50000,
    step=5000
)

margin = st.slider(
    "Keuntungan (%)",
    5,
    100,
    30
)

diskon = st.slider(
    "Diskon (%)",
    0,
    50,
    0
)

pajak = st.checkbox("Tambahkan Pajak 11%")

if st.button("Hitung"):

    total_modal = (modal * jumlah) + biaya_lain
    modal_per_produk = total_modal / jumlah

    harga_jual = modal_per_produk + (modal_per_produk * margin / 100)

    if diskon > 0:
        harga_jual = harga_jual - (harga_jual * diskon / 100)

    if pajak:
        harga_jual = harga_jual + (harga_jual * 0.11)

    keuntungan = harga_jual - modal_per_produk
    laba_total = keuntungan * jumlah

    st.success("Perhitungan Berhasil")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Modal per Produk", f"Rp {modal_per_produk:,.0f}")
        st.metric("Harga Jual", f"Rp {harga_jual:,.0f}")

    with col2:
        st.metric("Untung per Produk", f"Rp {keuntungan:,.0f}")
        st.metric("Estimasi Laba", f"Rp {laba_total:,.0f}")

    st.subheader("Ringkasan")

    st.write(f"**Produk:** {nama_produk}")
    st.write(f"Jumlah Produksi : {jumlah}")
    st.write(f"Total Modal : Rp {total_modal:,.0f}")
    st.write(f"Harga Jual yang Disarankan : Rp {harga_jual:,.0f}")

    if keuntungan > 50000:
        st.success("Margin keuntungan sangat baik.")
    elif keuntungan > 10000:
        st.info("Margin keuntungan cukup.")
    else:
        st.warning("Margin keuntungan kecil.")