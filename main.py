
import streamlit as st

st.set_page_config(
    page_title="Mahremiyet Kartı",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ Mahremiyet Kartı")
st.subheader("Sağlık bilgileriniz size özeldir.")

st.info(
    "Bu uygulama, kişisel sağlık bilgilerini "
    "açıklamadan doğrulama yapılmasını simüle eder."
)

st.divider()

st.header("Kullanıcı Bilgileri")

st.write("Demo Kullanıcı 001")

st.caption("Kurgusal veri kullanılmaktadır.")

st.divider()

st.header("Doğrulama İşlemi")

scenario = st.selectbox(
    "Gerekli sağlık koşulu:",
    [
        "Koşul sağlanıyor",
        "Koşul sağlanmıyor"
    ]
)

if st.button("Doğrulama Yap"):
    if scenario == "Koşul sağlanıyor":
        st.success("✓ DOĞRULAMA BAŞARILI")
        st.write("Gerekli koşul sağlanmıştır.")
    else:
        st.error("✕ DOĞRULAMA BAŞARISIZ")
        st.write("Gerekli koşul sağlanmamıştır.")

st.divider()

st.header("Gizli Tutulan Bilgiler")

st.write("🔒 Sağlık geçmişi: Gizli")
st.write("🔒 Aşı geçmişi: Gizli")
st.write("🔒 Test sonuçları: Gizli")

st.success(
    "Yalnızca doğrulama sonucu gösterilir."
)

st.caption(
    "Bu uygulama kurgusal verilerle çalışan "
    "eğitim amaçlı bir prototiptir. "
    "Gerçek sağlık verisi kullanmaz."
)

