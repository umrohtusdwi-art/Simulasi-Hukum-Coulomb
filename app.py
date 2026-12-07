#==============================================================================
# MEDIA PEMBELAJARAN INTERAKTIF HUKUM COULOMB (FISIKA SMA)
#==============================================================================

import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# 1. KONFIGURASI HALAMAN UTAMA
st.set_page_config(
    page_title="Simulasi Interaktif Hukum Coulomb | Fisika SMA",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. TAMPILAN TEMA UNGU & HITAM
st.markdown("""
<style>
    /* Latar belakang utama */
    .stApp {
        background-color: #05030a;
        background-image: 
            radial-gradient(circle at 15% 15%, rgba(147, 51, 234, 0.16) 0%, transparent 42%),
            radial-gradient(circle at 85% 85%, rgba(192, 38, 211, 0.14) 0%, transparent 42%);
        color: #f8fafc;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #090512;
        border-right: 1px solid rgba(168, 85, 247, 0.28);
    }
    [data-testid="stSidebar"] * {
        color: #f3e8ff !important;
    }
    [data-testid="stSidebar"] .stCaption {
        color: #c4b5fd !important;
    }

    /* Label input global */
    label, .stRadio label, .stCheckbox label, .stSlider label {
        color: #f3e8ff !important;
    }

    /* Kotak Input & Text Area (Tema Gelap Ungu-Hitam agar teks putih terbaca jelas) */
    .stTextInput input, .stTextArea textarea {
        background-color: #130b24 !important;
        color: #f8fafc !important;
        caret-color: #e879f9 !important;
        border: 1px solid rgba(168, 85, 247, 0.45) !important;
        border-radius: 12px !important;
    }
    .stTextInput input::placeholder, .stTextArea textarea::placeholder {
        color: #94a3b8 !important;
        opacity: 1 !important;
    }
    .stTextInput input:focus, .stTextArea textarea:focus {
        border-color: #e879f9 !important;
        box-shadow: 0 0 12px rgba(217, 70, 239, 0.35) !important;
    }

    /* Kartu Utama */
    .hero-card {
        background: rgba(15, 9, 28, 0.85);
        border: 1px solid rgba(168, 85, 247, 0.35);
        border-top: 4px solid #c084fc;
        border-radius: 22px;
        padding: 2.2rem 2rem;
        text-align: center;
        box-shadow: 0 0 35px rgba(147, 51, 234, 0.18);
        margin-bottom: 1.5rem;
    }

    /* Lencana Sapaan */
    .badge-sapaan {
        display: inline-block;
        background: rgba(168, 85, 247, 0.22);
        border: 1px solid rgba(192, 132, 252, 0.45);
        color: #f3e8ff;
        padding: 6px 18px;
        border-radius: 999px;
        font-size: 0.88rem;
        font-weight: 600;
        margin-bottom: 0.9rem;
    }

    /* Judul Utama */
    .judul-utama {
        font-size: 2.3rem;
        font-weight: 800;
        line-height: 1.25;
        background: linear-gradient(90deg, #ffffff, #e879f9, #a855f7);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.8rem;
    }

    /* Subjudul Pengantar */
    .kutipan-fisika {
        color: #e2e8f0;
        font-size: 1.02rem;
        max-width: 720px;
        margin: 0 auto 1rem auto;
        line-height: 1.6;
    }

    /* Kartu Konten Materi */
    .materi-card {
        background: rgba(18, 11, 34, 0.88);
        border: 1px solid rgba(168, 85, 247, 0.28);
        border-radius: 18px;
        padding: 1.4rem;
        margin-bottom: 1rem;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.35);
    }

    .materi-title {
        color: #e879f9;
        font-size: 1.15rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }

    /* Kotak Rumus */
    .rumus-box {
        background: linear-gradient(135deg, rgba(88, 28, 135, 0.38), rgba(15, 9, 28, 0.92));
        border: 1px solid rgba(192, 132, 252, 0.45);
        border-radius: 16px;
        padding: 1.1rem;
        text-align: center;
        margin: 0.8rem 0;
    }

    /* Kartu Hasil Metric Simulasi */
    div[data-testid="stMetric"] {
        background: rgba(24, 14, 44, 0.9);
        border: 1px solid rgba(192, 132, 252, 0.35);
        padding: 1rem 1.2rem;
        border-radius: 16px;
    }
    div[data-testid="stMetric"] label {
        color: #d8b4fe !important;
    }
    div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: #ffffff !important;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: rgba(15, 9, 28, 0.7);
        padding: 6px;
        border-radius: 14px;
        border: 1px solid rgba(168, 85, 247, 0.25);
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        color: #cbd5e1;
        font-weight: 600;
        padding: 8px 16px;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(90deg, #7e22ce, #c026d3) !important;
        color: white !important;
    }

    /* Tombol */
    div.stButton > button, div.stFormSubmitButton > button {
        background: linear-gradient(90deg, #7e22ce, #c026d3);
        color: white !important;
        border: 1px solid rgba(232, 121, 249, 0.45);
        border-radius: 12px;
        padding: 0.65rem 1.5rem;
        font-size: 0.98rem;
        font-weight: 700;
        box-shadow: 0 0 20px rgba(168, 85, 247, 0.35);
        transition: all 0.25s ease;
        width: 100%;
    }
    div.stButton > button:hover, div.stFormSubmitButton > button:hover {
        background: linear-gradient(90deg, #9333ea, #d946ef);
        box-shadow: 0 0 30px rgba(217, 70, 239, 0.65);
        border-color: #f0abfc;
    }
</style>
""", unsafe_allow_html=True)

# 3. NAVIGASI HALAMAN
DAFTAR_MENU = [
    "1. Halaman Beranda",
    "2. Menu Materi",
    "3. Visualisasi Interaksi Muatan",
    "4. Simulasi Interaktif",
    "5. LKPD Digital",
    "6. Contoh & Latihan Soal",
    "🔐 Panel Rekap Guru"
]

if "halaman_aktif" not in st.session_state:
    st.session_state.halaman_aktif = DAFTAR_MENU[0]

if "rekap_lkpd_siswa" not in st.session_state:
    st.session_state.rekap_lkpd_siswa = []

def pindah_halaman(nama_halaman):
    st.session_state.halaman_aktif = nama_halaman

# 4. FUNGSI GAMBAR & GRAFIK
def buat_ilustrasi_beranda(jenis_q2="Negatif (-)"):
    """Gambar ilustrasi interaksi dua muatan listrik (q1 dan q2) di halaman depan."""
    fig, ax = plt.subplots(figsize=(7, 2.5))
    fig.patch.set_facecolor('#090512')
    ax.set_facecolor('#090512')

    x1, y1 = -1.6, 0
    x2, y2 = 1.6, 0

    ax.plot([x1, x2], [y1, y2], color='#a855f7', linestyle='--', linewidth=1.8, alpha=0.75, zorder=1)

    # Muatan q1 (+ Positif)
    ax.add_patch(patches.Circle((x1, y1), 0.55, color='#d946ef', alpha=0.22, zorder=2))
    ax.add_patch(patches.Circle((x1, y1), 0.42, facecolor='#c026d3', edgecolor='#f5d0fe', linewidth=2, zorder=3))
    ax.text(x1, y1, "+", color='white', fontsize=20, fontweight='bold', ha='center', va='center', zorder=4)
    ax.text(x1, -0.78, "Muatan (+$q_1$)", color='#f0abfc', fontsize=10, fontweight='bold', ha='center')

    if jenis_q2 == "Negatif (-)":
        warna_glow, warna_inti, warna_tepi = '#8b5cf6', '#5b21b6', '#ddd6fe'
        simbol_q2, label_q2, teks_gaya = "−", "Muatan (−$q_2$)", "Gaya Tarik-Menarik (→  ←)"
        ax.annotate('', xy=(-0.55, 0.25), xytext=(-1.15, 0.25),
                    arrowprops=dict(arrowstyle='->', color='#e879f9', lw=2.2))
        ax.annotate('', xy=(0.55, 0.25), xytext=(1.15, 0.25),
                    arrowprops=dict(arrowstyle='->', color='#e879f9', lw=2.2))
    else:
        warna_glow, warna_inti, warna_tepi = '#d946ef', '#c026d3', '#f5d0fe'
        simbol_q2, label_q2, teks_gaya = "+", "Muatan (+$q_2$)", "Gaya Tolak-Menolak (←  →)"
        ax.annotate('', xy=(-2.65, 0.25), xytext=(-2.05, 0.25),
                    arrowprops=dict(arrowstyle='->', color='#e879f9', lw=2.2))
        ax.annotate('', xy=(2.65, 0.25), xytext=(2.05, 0.25),
                    arrowprops=dict(arrowstyle='->', color='#e879f9', lw=2.2))

    ax.add_patch(patches.Circle((x2, y2), 0.55, color=warna_glow, alpha=0.22, zorder=2))
    ax.add_patch(patches.Circle((x2, y2), 0.42, facecolor=warna_inti, edgecolor=warna_tepi, linewidth=2, zorder=3))
    ax.text(x2, y2, simbol_q2, color='white', fontsize=20, fontweight='bold', ha='center', va='center', zorder=4)
    ax.text(x2, -0.78, label_q2, color='#c4b5fd', fontsize=10, fontweight='bold', ha='center')

    ax.text(0, 0.68, teks_gaya, color='#f3e8ff', fontsize=10, fontweight='bold',
            ha='center', bbox=dict(boxstyle='round,pad=0.35', facecolor='#2e1065', edgecolor='#a855f7', lw=1))

    ax.set_xlim(-3.2, 3.2)
    ax.set_ylim(-1.1, 1.1)
    ax.axis('off')
    plt.tight_layout()
    return fig


def buat_visualisasi_interaksi(q1_jenis, q2_jenis, tampilkan_medan=True):
    """Gambar pola interaksi dan arah garis medan listrik antara q1 dan q2."""
    fig, ax = plt.subplots(figsize=(8, 4.0))
    fig.patch.set_facecolor('#090512')
    ax.set_facecolor('#090512')

    x1, y1 = -2.0, 0.0
    x2, y2 = 2.0, 0.0
    sejenis = (q1_jenis == q2_jenis)

    if tampilkan_medan:
        if not sejenis:
            x_curve = np.linspace(x1 + 0.45, x2 - 0.45, 100)
            for amp in [-1.3, -0.75, 0.0, 0.75, 1.3]:
                y_curve = amp * np.cos((np.pi / 2) * (x_curve / 1.55))
                ax.plot(x_curve, y_curve, color='#a855f7', alpha=0.35, lw=1.3, zorder=1)
        else:
            for arah_y in [-1, 1]:
                for skala in [0.45, 0.95, 1.45]:
                    t = np.linspace(0.45, 1.85, 60)
                    y_rep = arah_y * skala * ((t - 0.35) ** 1.7)
                    ax.plot(x1 + t, y_rep, color='#c084fc', alpha=0.32, lw=1.2, zorder=1)
                    ax.plot(x2 - t, y_rep, color='#c084fc', alpha=0.32, lw=1.2, zorder=1)

    ax.plot([x1, x2], [y1, y2], color='#6b21a8', linestyle=':', linewidth=1.5, zorder=1)

    def gambar_bola(x, y, jenis, label_teks):
        if jenis == "Positif (+)":
            glow, inti, tepi, simbol, warna_teks = '#d946ef', '#c026d3', '#f5d0fe', '+', '#f0abfc'
        else:
            glow, inti, tepi, simbol, warna_teks = '#8b5cf6', '#5b21b6', '#ddd6fe', '−', '#c4b5fd'
        ax.add_patch(patches.Circle((x, y), 0.72, color=glow, alpha=0.2, zorder=2))
        ax.add_patch(patches.Circle((x, y), 0.52, facecolor=inti, edgecolor=tepi, lw=2.2, zorder=3))
        ax.text(x, y, simbol, color='white', fontsize=24, fontweight='bold', ha='center', va='center', zorder=4)
        ax.text(x, -0.95, f"{label_teks} ({simbol})", color=warna_teks, fontsize=11, fontweight='bold', ha='center')

    gambar_bola(x1, y1, q1_jenis, "$q_1$")
    gambar_bola(x2, y2, q2_jenis, "$q_2$")

    if sejenis:
        status_teks = "GAYA TOLAK-MENOLAK (Muatan Sejenis)"
        ax.annotate('', xy=(x1 - 1.55, 0), xytext=(x1 - 0.62, 0),
                    arrowprops=dict(arrowstyle='->', color='#f0abfc', lw=3))
        ax.text(x1 - 1.1, 0.25, "$F_{12}$", color='#f0abfc', fontsize=11, fontweight='bold', ha='center')

        ax.annotate('', xy=(x2 + 1.55, 0), xytext=(x2 + 0.62, 0),
                    arrowprops=dict(arrowstyle='->', color='#f0abfc', lw=3))
        ax.text(x2 + 1.1, 0.25, "$F_{21}$", color='#f0abfc', fontsize=11, fontweight='bold', ha='center')
    else:
        status_teks = "GAYA TARIK-MENARIK (Muatan Berlawanan Jenis)"
        ax.annotate('', xy=(x1 + 1.55, 0), xytext=(x1 + 0.62, 0),
                    arrowprops=dict(arrowstyle='->', color='#f0abfc', lw=3))
        ax.text(x1 + 1.1, 0.25, "$F_{12}$", color='#f0abfc', fontsize=11, fontweight='bold', ha='center')

        ax.annotate('', xy=(x2 - 1.55, 0), xytext=(x2 - 0.62, 0),
                    arrowprops=dict(arrowstyle='->', color='#f0abfc', lw=3))
        ax.text(x2 - 1.1, 0.25, "$F_{21}$", color='#f0abfc', fontsize=11, fontweight='bold', ha='center')

    ax.text(0, 1.45, status_teks, color='#ffffff', fontsize=10.5, fontweight='bold', ha='center',
            bbox=dict(boxstyle='round,pad=0.45', facecolor='#3b0764', edgecolor='#d946ef', lw=1.3))

    ax.set_xlim(-4.2, 4.2)
    ax.set_ylim(-1.4, 1.9)
    ax.axis('off')
    plt.tight_layout()
    return fig


def buat_simulasi_dinamis(q1_uC, q2_uC, r_cm, gaya_F):
    """Simulasi posisi muatan q1, q2 dan panjang vektor gaya berdasarkan jarak r."""
    fig, ax = plt.subplots(figsize=(8.5, 3.6))
    fig.patch.set_facecolor('#090512')
    ax.set_facecolor('#090512')

    setengah_jarak = 0.5 + (r_cm / 10.0) * 2.5
    x1, x2 = -setengah_jarak, setengah_jarak
    y = 0.25

    rad1 = 0.30 + (abs(q1_uC) / 10.0) * 0.25
    rad2 = 0.30 + (abs(q2_uC) / 10.0) * 0.25

    # Garis ukur jarak
    y_mistar = -0.95
    ax.plot([x1, x2], [y_mistar, y_mistar], color='#a855f7', lw=2)
    ax.plot([x1, x1], [y_mistar - 0.12, y_mistar + 0.12], color='#e879f9', lw=2)
    ax.plot([x2, x2], [y_mistar - 0.12, y_mistar + 0.12], color='#e879f9', lw=2)
    ax.text(0, y_mistar - 0.28, f"Jarak r = {r_cm:.1f} cm ({r_cm/100:.3f} m)",
            color='#e9d5ff', fontsize=9.5, fontweight='bold', ha='center')

    ax.plot([x1, x1], [y_mistar, y], color='#6b21a8', linestyle=':', lw=1)
    ax.plot([x2, x2], [y_mistar, y], color='#6b21a8', linestyle=':', lw=1)

    def style_muatan(q):
        if q > 0:
            return '#d946ef', '#c026d3', '#f5d0fe', '+'
        elif q < 0:
            return '#8b5cf6', '#5b21b6', '#ddd6fe', '−'
        else:
            return '#64748b', '#334155', '#cbd5e1', '0'

    g1, i1, t1, s1 = style_muatan(q1_uC)
    g2, i2, t2, s2 = style_muatan(q2_uC)

    ax.add_patch(patches.Circle((x1, y), rad1 + 0.15, color=g1, alpha=0.22, zorder=2))
    ax.add_patch(patches.Circle((x1, y), rad1, facecolor=i1, edgecolor=t1, lw=2, zorder=3))
    ax.text(x1, y, s1, color='white', fontsize=18, fontweight='bold', ha='center', va='center', zorder=4)
    ax.text(x1, y + rad1 + 0.28, f"$q_1$ = {q1_uC:+.1f} μC", color='#f0abfc', fontsize=9.5, fontweight='bold', ha='center')

    ax.add_patch(patches.Circle((x2, y), rad2 + 0.15, color=g2, alpha=0.22, zorder=2))
    ax.add_patch(patches.Circle((x2, y), rad2, facecolor=i2, edgecolor=t2, lw=2, zorder=3))
    ax.text(x2, y, s2, color='white', fontsize=18, fontweight='bold', ha='center', va='center', zorder=4)
    ax.text(x2, y + rad2 + 0.28, f"$q_2$ = {q2_uC:+.1f} μC", color='#c4b5fd', fontsize=9.5, fontweight='bold', ha='center')

    if q1_uC == 0 or q2_uC == 0:
        status = "TIDAK ADA GAYA LISTRIK (Salah satu muatan bernilai nol)"
    else:
        panjang_panah = min(1.8, max(0.35, 0.35 + np.log10(gaya_F + 1) * 0.42))
        if (q1_uC > 0 and q2_uC > 0) or (q1_uC < 0 and q2_uC < 0):
            status = f"TOLAK-MENOLAK | F = {gaya_F:,.2f} N"
            ax.annotate('', xy=(x1 - rad1 - panjang_panah, y), xytext=(x1 - rad1 - 0.05, y),
                        arrowprops=dict(arrowstyle='->', color='#f0abfc', lw=3))
            ax.annotate('', xy=(x2 + rad2 + panjang_panah, y), xytext=(x2 + rad2 + 0.05, y),
                        arrowprops=dict(arrowstyle='->', color='#f0abfc', lw=3))
        else:
            status = f"TARIK-MENARIK | F = {gaya_F:,.2f} N"
            batas_kiri = min(-0.08, x1 + rad1 + panjang_panah)
            batas_kanan = max(0.08, x2 - rad2 - panjang_panah)
            ax.annotate('', xy=(batas_kiri, y), xytext=(x1 + rad1 + 0.05, y),
                        arrowprops=dict(arrowstyle='->', color='#f0abfc', lw=3))
            ax.annotate('', xy=(batas_kanan, y), xytext=(x2 - rad2 - 0.05, y),
                        arrowprops=dict(arrowstyle='->', color='#f0abfc', lw=3))

    ax.text(0, 1.38, status, color='#ffffff', fontsize=10, fontweight='bold', ha='center',
            bbox=dict(boxstyle='round,pad=0.4', facecolor='#3b0764', edgecolor='#d946ef', lw=1.2))

    ax.set_xlim(-5.2, 5.2)
    ax.set_ylim(-1.45, 1.75)
    ax.axis('off')
    plt.tight_layout()
    return fig


def buat_grafik_kurva_F_r(q1_uC, q2_uC, r_cm_saat_ini, gaya_saat_ini):
    """Grafik hubungan Gaya Coulomb (F) terhadap Jarak (r)."""
    k = 9e9
    q1_C = abs(q1_uC) * 1e-6
    q2_C = abs(q2_uC) * 1e-6

    r_array_cm = np.linspace(1.0, 10.0, 200)
    r_array_m = r_array_cm / 100.0
    F_array = k * (q1_C * q2_C) / (r_array_m ** 2)

    fig, ax = plt.subplots(figsize=(6.5, 3.6))
    fig.patch.set_facecolor('#090512')
    ax.set_facecolor('#0f091c')

    ax.plot(r_array_cm, F_array, color='#c084fc', lw=2.5, label=r'Kurva $F(r) \propto 1/r^2$')
    ax.fill_between(r_array_cm, F_array, color='#9333ea', alpha=0.18)

    ax.scatter([r_cm_saat_ini], [gaya_saat_ini], color='#f0abfc', edgecolor='#ffffff',
               s=95, zorder=5, label=f'Titik Percobaan ({r_cm_saat_ini:.1f} cm, {gaya_saat_ini:.1f} N)')

    ax.set_title("Grafik Hubungan Gaya Coulomb (F) terhadap Jarak (r)", color='#f3e8ff', fontsize=10.5, fontweight='bold', pad=10)
    ax.set_xlabel("Jarak Antarmuatan r (cm)", color='#d8b4fe', fontsize=9.5)
    ax.set_ylabel("Gaya Coulomb F (Newton)", color='#d8b4fe', fontsize=9.5)
    ax.tick_params(colors='#cbd5e1', labelsize=8.5)
    ax.grid(True, linestyle='--', alpha=0.2, color='#a855f7')
    ax.legend(facecolor='#1e1035', edgecolor='#a855f7', labelcolor='#f3e8ff', fontsize=8.5)

    for spine in ax.spines.values():
        spine.set_edgecolor('#6b21a8')

    plt.tight_layout()
    return fig


# 5. SIDEBAR NAVIGASI
with st.sidebar:
    st.markdown("### ⚡ Lab Virtual Fisika")
    st.caption("Materi: Listrik Statis — Hukum Coulomb")
    st.divider()

    pilihan = st.radio(
        "Daftar Menu Pembelajaran:",
        DAFTAR_MENU,
        index=DAFTAR_MENU.index(st.session_state.halaman_aktif)
    )
    if pilihan != st.session_state.halaman_aktif:
        st.session_state.halaman_aktif = pilihan
        st.rerun()


# ==============================================================================
# 1. HALAMAN BERANDA
# ==============================================================================
if st.session_state.halaman_aktif == "1. Halaman Beranda":
    st.markdown("""
    <div class="hero-card">
        <div class="badge-sapaan">⚡ Fisika SMA Kelas XII • Listrik Statis</div>
        <div class="judul-utama">Media Pembelajaran Interaktif<br>Hukum Coulomb</div>
        <p class="kutipan-fisika">
            Pelajari interaksi gaya listrik antara dua muatan melalui materi ringkas, visualisasi garis medan, 
            simulasi percobaan langsung, LKPD digital, dan latihan soal evaluasi.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col_kiri, col_tengah, col_kanan = st.columns([1, 2.2, 1])
    with col_tengah:
        jenis_q2 = st.radio(
            "Pilih jenis muatan q₂ untuk melihat contoh interaksi:",
            ["Negatif (-)", "Positif (+)"],
            horizontal=True
        )
        fig_beranda = buat_ilustrasi_beranda(jenis_q2)
        st.pyplot(fig_beranda, use_container_width=True)

        st.write("")
        if st.button("MULAI BELAJAR ➔"):
            pindah_halaman("2. Menu Materi")
            st.rerun()


# ==============================================================================
# 2. MENU MATERI
# ==============================================================================
elif st.session_state.halaman_aktif == "2. Menu Materi":
    st.markdown("""
    <div class="hero-card" style="padding: 1.8rem; text-align: left;">
        <div class="badge-sapaan">📖 Bagian 2 • Konsep Dasar</div>
        <div class="judul-utama" style="font-size: 2rem; margin-bottom: 0.4rem;">Materi Listrik Statis & Hukum Coulomb</div>
        <p style="color: #cbd5e1; margin: 0;">
            Silakan pelajari ketiga bagian materi di bawah ini secara berurutan sebelum mencoba simulasi.
        </p>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs([
        "1. Fenomena Listrik Statis",
        "2. Jenis & Interaksi Muatan",
        "3. Bunyi & Persamaan Hukum Coulomb"
    ])

    with tab1:
        col_m1, col_m2 = st.columns([1.3, 1])
        with col_m1:
            st.markdown("""
            <div class="materi-card">
                <div class="materi-title">⚡ Pengertian Listrik Statis</div>
                <p style="color: #e2e8f0; line-height: 1.7; font-size: 0.95rem;">
                    <b>Listrik statis</b> adalah gejala kelistrikan yang ditimbulkan oleh muatan listrik yang diam (tidak mengalir) pada permukaan suatu benda. 
                    Muatan ini muncul karena adanya perpindahan elektron ketika dua benda saling bergesekan.
                </p>
            </div>
            <div class="materi-card">
                <div class="materi-title">🌍 Contoh dalam Kehidupan Sehari-hari</div>
                <ul style="color: #cbd5e1; line-height: 1.8; font-size: 0.93rem;">
                    <li><b>Penggaris Plastik & Rambut:</b> Penggaris plastik yang digosokkan ke rambut kering dapat menarik potongan kertas kecil.</li>
                    <li><b>Balon & Dinding:</b> Balon karet yang digosokkan ke kain wol dapat menempel pada dinding.</li>
                    <li><b>Petir:</b> Loncatan muatan listrik statis dalam jumlah besar antara awan dan permukaan bumi.</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        with col_m2:
            st.markdown("""
            <div class="materi-card" style="height: 100%; border-color: rgba(217, 70, 239, 0.4);">
                <div class="materi-title">🔬 Proses Terjadinya Muatan Listrik</div>
                <p style="color: #e2e8f0; font-size: 0.93rem; line-height: 1.65;">
                    Setiap atom terdiri atas <b>proton (+)</b>, <b>neutron (netral)</b>, dan <b>elektron (−)</b>.
                </p>
                <div style="background: rgba(88, 28, 135, 0.28); padding: 12px; border-radius: 12px; margin-bottom: 10px;">
                    <strong style="color: #f0abfc;">• Benda Bermuatan Positif (+):</strong><br>
                    <span style="font-size: 0.88rem; color: #e2e8f0;">Benda kekurangan elektron karena sebagian elektronnya berpindah ke benda lain.</span>
                </div>
                <div style="background: rgba(59, 7, 100, 0.35); padding: 12px; border-radius: 12px;">
                    <strong style="color: #c4b5fd;">• Benda Bermuatan Negatif (−):</strong><br>
                    <span style="font-size: 0.88rem; color: #e2e8f0;">Benda kelebihan elektron karena menerima tambahan elektron dari benda lain.</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with tab2:
        col_i1, col_i2 = st.columns(2)
        with col_i1:
            st.markdown("""
            <div class="materi-card" style="border-top: 3px solid #d946ef;">
                <div class="materi-title">🔄 Sifat Interaksi Dua Muatan</div>
                <p style="color: #e2e8f0; line-height: 1.7; font-size: 0.95rem;">
                    Apabila dua benda bermuatan listrik didekatkan, keduanya akan saling mengerjakan gaya listrik:
                </p>
                <ul style="color: #f3e8ff; line-height: 1.9; font-size: 0.95rem;">
                    <li><b>Muatan Sejenis ((+) dengan (+) atau (−) dengan (−)):</b><br>Kedua muatan saling <b>tolak-menolak</b>.</li>
                    <li><b>Muatan Berlawanan Jenis ((+) dengan (−)):</b><br>Kedua muatan saling <b>tarik-menarik</b>.</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        with col_i2:
            st.markdown("""
            <div class="materi-card" style="border-top: 3px solid #8b5cf6;">
                <div class="materi-title">📊 Faktor yang Memengaruhi Besar Gaya Coulomb</div>
                <p style="color: #e2e8f0; line-height: 1.7; font-size: 0.95rem;">
                    Berdasarkan percobaan Charles Augustin de Coulomb, besar gaya listrik bergantung pada dua besaran:
                </p>
                <div style="background: rgba(168, 85, 247, 0.15); padding: 11px; border-radius: 10px; margin-bottom: 10px;">
                    <strong style="color: #e879f9;">1. Besar Kedua Muatan (q₁ dan q₂):</strong><br>
                    <span style="font-size: 0.88rem; color: #cbd5e1;">Semakin besar muatan listriknya, semakin besar gaya Coulomb yang bekerja (berbanding lurus).</span>
                </div>
                <div style="background: rgba(168, 85, 247, 0.15); padding: 11px; border-radius: 10px;">
                    <strong style="color: #c084fc;">2. Jarak Antarmuatan (r):</strong><br>
                    <span style="font-size: 0.88rem; color: #cbd5e1;">Semakin jauh jarak kedua muatan, gaya Coulomb berkurang drastis (berbanding terbalik dengan kuadrat jarak).</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with tab3:
        st.markdown("""
        <div class="materi-card">
            <div class="materi-title">📜 Bunyi Hukum Coulomb</div>
            <p style="color: #f3e8ff; font-size: 1rem; font-style: italic; line-height: 1.65;">
                “Besar gaya tarik-menarik atau tolak-menolak antara dua benda bermuatan listrik berbanding lurus dengan besar masing-masing muatan dan berbanding terbalik dengan kuadrat jarak antara kedua muatan tersebut.”
            </p>
        </div>
        """, unsafe_allow_html=True)

        col_r1, col_r2 = st.columns([1, 1.3])
        with col_r1:
            st.markdown("""
            <div class="rumus-box">
                <span style="font-size: 0.8rem; color: #e9d5ff; text-transform: uppercase; letter-spacing: 1px;">Rumus Hukum Coulomb</span>
            </div>
            """, unsafe_allow_html=True)
            st.latex(r"F = k \frac{|q_1 \cdot q_2|}{r^2}")
            st.caption("Keterangan: Tanda mutlak digunakan saat menghitung besar gaya (N), sedangkan tanda (+) dan (−) menunjukkan arah interaksi (tarik-menarik atau tolak-menolak).")

        with col_r2:
            st.markdown("""
            <div class="materi-card">
                <div class="materi-title">📌 Keterangan Simbol & Satuan SI</div>
                <ul style="color: #e2e8f0; line-height: 1.85; font-size: 0.93rem;">
                    <li><b>F</b> = Gaya Coulomb (<b>Newton, N</b>)</li>
                    <li><b>k</b> = Konstanta Coulomb di udara/ruang hampa (<b>9 × 10⁹ N·m²/C²</b>)</li>
                    <li><b>q₁</b> = Besar muatan listrik pertama (<b>Coulomb, C</b>)</li>
                    <li><b>q₂</b> = Besar muatan listrik kedua (<b>Coulomb, C</b>)</li>
                    <li><b>r</b> = Jarak antara kedua muatan (<b>meter, m</b>)</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

    st.write("")
    col_nav1, col_nav2, col_nav3 = st.columns([1, 2, 1])
    with col_nav1:
        if st.button("⬅ Beranda"):
            pindah_halaman("1. Halaman Beranda")
            st.rerun()
    with col_nav3:
        if st.button("Lanjut Visualisasi ➔"):
            pindah_halaman("3. Visualisasi Interaksi Muatan")
            st.rerun()


# ==============================================================================
# 3. VISUALISASI INTERAKSI MUATAN
# ==============================================================================
elif st.session_state.halaman_aktif == "3. Visualisasi Interaksi Muatan":
    st.markdown("""
    <div class="hero-card" style="padding: 1.8rem; text-align: left;">
        <div class="badge-sapaan">🧲 Bagian 3 • Pengamatan Arah Gaya</div>
        <div class="judul-utama" style="font-size: 2rem; margin-bottom: 0.4rem;">Visualisasi Interaksi Dua Muatan Listrik</div>
        <p style="color: #cbd5e1; margin: 0;">
            Ubah jenis muatan q₁ dan q₂ untuk melihat arah vektor gaya Coulomb serta pola garis medan listriknya.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col_kontrol, col_kanvas = st.columns([1, 1.8])
    with col_kontrol:
        st.markdown("""
        <div class="materi-card">
            <div class="materi-title">🎛️ Pengaturan Jenis Muatan</div>
            <p style="color: #cbd5e1; font-size: 0.88rem; margin-bottom: 0;">Pilih jenis muatan untuk q₁ dan q₂:</p>
        </div>
        """, unsafe_allow_html=True)

        q1_jenis = st.radio("Jenis Muatan q₁:", ["Positif (+)", "Negatif (-)"], index=0, horizontal=True)
        q2_jenis = st.radio("Jenis Muatan q₂:", ["Positif (+)", "Negatif (-)"], index=1, horizontal=True)
        tampil_medan = st.checkbox("Tampilkan Garis Medan Listrik", value=True)

        st.write("")
        if q1_jenis == q2_jenis:
            st.markdown(f"""
            <div class="materi-card" style="border-left: 4px solid #e879f9;">
                <div class="materi-title">⚡ Hasil Pengamatan: Tolak-Menolak</div>
                <p style="color: #e2e8f0; font-size: 0.9rem; line-height: 1.6; margin: 0;">
                    Muatan <b>q₁ ({q1_jenis})</b> dan <b>q₂ ({q2_jenis})</b> bertanda <b>sejenis</b>, sehingga kedua muatan saling tolak-menolak menjauh.
                </p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="materi-card" style="border-left: 4px solid #a855f7;">
                <div class="materi-title">⚡ Hasil Pengamatan: Tarik-Menarik</div>
                <p style="color: #e2e8f0; font-size: 0.9rem; line-height: 1.6; margin: 0;">
                    Muatan <b>q₁ ({q1_jenis})</b> dan <b>q₂ ({q2_jenis})</b> bertanda <b>berlawanan jenis</b>, sehingga kedua muatan saling tarik-menarik mendekat.
                </p>
            </div>
            """, unsafe_allow_html=True)

    with col_kanvas:
        fig_vis = buat_visualisasi_interaksi(q1_jenis, q2_jenis, tampil_medan)
        st.pyplot(fig_vis, use_container_width=True)

    st.write("")
    col_v1, col_v2, col_v3 = st.columns([1, 2, 1])
    with col_v1:
        if st.button("⬅ Menu Materi"):
            pindah_halaman("2. Menu Materi")
            st.rerun()
    with col_v3:
        if st.button("Lanjut Simulasi Interaktif ➔"):
            pindah_halaman("4. Simulasi Interaktif")
            st.rerun()


# ==============================================================================
# 4. SIMULASI INTERAKTIF
# ==============================================================================
elif st.session_state.halaman_aktif == "4. Simulasi Interaktif":
    st.markdown("""
    <div class="hero-card" style="padding: 1.8rem; text-align: left;">
        <div class="badge-sapaan">🎛️ Bagian 4 • Percobaan Virtual</div>
        <div class="judul-utama" style="font-size: 2rem; margin-bottom: 0.4rem;">Simulasi Interaktif Hukum Coulomb</div>
        <p style="color: #cbd5e1; margin: 0;">
            Geser pengaturan besar muatan (q₁, q₂) dan jarak (r) untuk mengamati perubahan besar Gaya Coulomb (F) serta grafik hubungannya.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col_sim_ctrl, col_sim_view = st.columns([1, 1.85])

    with col_sim_ctrl:
        st.markdown("""
        <div class="materi-card">
            <div class="materi-title">🎚️ Variabel Percobaan</div>
            <p style="color: #cbd5e1; font-size: 0.86rem; margin-bottom: 0;">Atur besar muatan (μC) dan jarak pisah (cm):</p>
        </div>
        """, unsafe_allow_html=True)

        q1_uC = st.slider("Besar Muatan q₁ (μC):", min_value=-10.0, max_value=10.0, value=4.0, step=0.5)
        q2_uC = st.slider("Besar Muatan q₂ (μC):", min_value=-10.0, max_value=10.0, value=-6.0, step=0.5)
        r_cm = st.slider("Jarak Antarmuatan r (cm):", min_value=1.0, max_value=10.0, value=3.0, step=0.5)

        k_const = 9e9
        q1_C = abs(q1_uC) * 1e-6
        q2_C = abs(q2_uC) * 1e-6
        r_m = r_cm / 100.0
        gaya_F = k_const * (q1_C * q2_C) / (r_m ** 2)

        if q1_uC == 0 or q2_uC == 0:
            jenis_interaksi = "Netral (0 N)"
        elif (q1_uC > 0 and q2_uC > 0) or (q1_uC < 0 and q2_uC < 0):
            jenis_interaksi = "Tolak-Menolak"
        else:
            jenis_interaksi = "Tarik-Menarik"

        st.write("")
        st.metric(label="⚡ Besar Gaya Coulomb (F)", value=f"{gaya_F:,.2f} N", delta=jenis_interaksi)
        st.caption(f"Satuan SI: |q₁| = {q1_C:.1e} C | |q₂| = {q2_C:.1e} C | r = {r_m:.3f} m")

    with col_sim_view:
        fig_sim = buat_simulasi_dinamis(q1_uC, q2_uC, r_cm, gaya_F)
        st.pyplot(fig_sim, use_container_width=True)

        fig_kurva = buat_grafik_kurva_F_r(q1_uC, q2_uC, r_cm, gaya_F)
        st.pyplot(fig_kurva, use_container_width=True)

    st.write("")
    col_s1, col_s2, col_s3 = st.columns([1, 2, 1])
    with col_s1:
        if st.button("⬅ Visualisasi Muatan"):
            pindah_halaman("3. Visualisasi Interaksi Muatan")
            st.rerun()
    with col_s3:
        if st.button("Lanjut LKPD Digital ➔"):
            pindah_halaman("5. LKPD Digital")
            st.rerun()


# ==============================================================================
# 5. LKPD DIGITAL
# ==============================================================================
elif st.session_state.halaman_aktif == "5. LKPD Digital":
    st.markdown("""
    <div class="hero-card" style="padding: 1.8rem; text-align: left;">
        <div class="badge-sapaan">📝 Bagian 5 • Lembar Kerja Peserta Didik</div>
        <div class="judul-utama" style="font-size: 2rem; margin-bottom: 0.4rem;">LKPD Digital: Percobaan Hukum Coulomb</div>
        <p style="color: #cbd5e1; margin: 0;">
            Lakukan pengambilan data melalui menu <b>Simulasi Interaktif</b>, lalu isikan hasil pengamatan dan kesimpulan pada lembar kerja berikut.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col_id1, col_id2, col_id3 = st.columns([1.5, 1, 1.2])
    with col_id1:
        nama_siswa = st.text_input("Nama Lengkap Siswa:", placeholder="Contoh: Ahmad Fauzan")
    with col_id2:
        kelas_siswa = st.text_input("Kelas:", placeholder="Contoh: XII IPA 1")
    with col_id3:
        st.write("")
        st.write("")
        if st.button("🎛️ Buka Simulasi Percobaan ➔"):
            pindah_halaman("4. Simulasi Interaktif")
            st.rerun()

    st.write("")

    st.markdown("""
    <div class="materi-card">
        <div class="materi-title">🧪 Kegiatan 1: Pengaruh Besar Muatan (q₁ dan q₂) terhadap Gaya Coulomb (F)</div>
        <p style="color: #e2e8f0; font-size: 0.92rem; line-height: 1.6; margin-bottom: 0;">
            <b>Langkah Kerja:</b> Atur jarak tetap pada <b>r = 3,0 cm</b> di menu Simulasi Interaktif, kemudian ubah nilai muatan q₁ dan q₂ sesuai tabel di bawah ini dan catat hasilnya:
        </p>
    </div>
    """, unsafe_allow_html=True)

    df_kegiatan1 = pd.DataFrame({
        "Percobaan": [1, 2, 3, 4],
        "Muatan q₁ (μC)": ["+2.0", "+4.0", "+4.0", "+4.0"],
        "Muatan q₂ (μC)": ["-2.0", "-2.0", "-6.0", "+6.0"],
        "Jarak r (cm)": ["3.0", "3.0", "3.0", "3.0"],
        "Gaya Coulomb F (N) [Isi]": ["", "", "", ""],
        "Sifat Interaksi [Isi]": ["", "", "", ""]
    })
    hasil_tabel1 = st.data_editor(
        df_kegiatan1,
        use_container_width=True,
        hide_index=True,
        disabled=["Percobaan", "Muatan q₁ (μC)", "Muatan q₂ (μC)", "Jarak r (cm)"],
        key="tabel_lkpd_1"
    )

    st.write("")

    st.markdown("""
    <div class="materi-card">
        <div class="materi-title">📏 Kegiatan 2: Pengaruh Jarak Antarmuatan (r) terhadap Gaya Coulomb (F)</div>
        <p style="color: #e2e8f0; font-size: 0.92rem; line-height: 1.6; margin-bottom: 0;">
            <b>Langkah Kerja:</b> Atur muatan tetap pada <b>q₁ = +6,0 μC</b> dan <b>q₂ = −1,0 μC</b>, kemudian ubah jarak (r) sesuai tabel di bawah ini dan catat hasilnya:
        </p>
    </div>
    """, unsafe_allow_html=True)

    df_kegiatan2 = pd.DataFrame({
        "Percobaan": [1, 2, 3, 4],
        "Muatan q₁ (μC)": ["+6.0", "+6.0", "+6.0", "+6.0"],
        "Muatan q₂ (μC)": ["-1.0", "-1.0", "-1.0", "-1.0"],
        "Jarak r (cm)": ["1.0", "2.0", "3.0", "4.0"],
        "Gaya Coulomb F (N) [Isi]": ["", "", "", ""],
        "Perubahan Gaya (Makin Besar/Kecil) [Isi]": ["", "", "", ""]
    })
    hasil_tabel2 = st.data_editor(
        df_kegiatan2,
        use_container_width=True,
        hide_index=True,
        disabled=["Percobaan", "Muatan q₁ (μC)", "Muatan q₂ (μC)", "Jarak r (cm)"],
        key="tabel_lkpd_2"
    )

    st.write("")

    st.markdown("""
    <div class="materi-card">
        <div class="materi-title">💡 Pertanyaan Diskusi & Kesimpulan</div>
    </div>
    """, unsafe_allow_html=True)

    jawab_1 = st.text_area(
        "1. Berdasarkan data Kegiatan 1, bagaimana hubungan antara besar muatan listrik (q₁ dan q₂) dengan besar Gaya Coulomb (F) apabila jaraknya dibuat tetap?",
        placeholder="Tuliskan jawabanmu di sini..."
    )
    jawab_2 = st.text_area(
        "2. Berdasarkan data Kegiatan 2, bagaimana pengaruh pertambahan jarak (r) terhadap besar Gaya Coulomb (F)?",
        placeholder="Tuliskan jawabanmu di sini..."
    )
    jawab_3 = st.text_area(
        "3. Tuliskan kesimpulan akhir mengenai faktor-faktor yang memengaruhi besar dan arah Gaya Coulomb!",
        placeholder="Tuliskan kesimpulanmu di sini..."
    )

    if st.button("📤 Kirim Jawaban LKPD ke Guru"):
        if not nama_siswa.strip() or not kelas_siswa.strip():
            st.warning("⚠️ Silakan isi **Nama Lengkap** dan **Kelas** terlebih dahulu sebelum mengirim LKPD.")
        else:
            kunci_t1_F = [40.0, 80.0, 240.0, 240.0]
            kunci_t1_sifat = ["tarik", "tarik", "tarik", "tolak"]
            kunci_t2_F = [540.0, 135.0, 60.0, 33.75]
            kunci_t2_arah = ["besar", "kecil", "kecil", "kecil"]

            skor_lkpd = 0
            detail_penilaian_lkpd = []

            for idx, row in hasil_tabel1.iterrows():
                try:
                    val_f = float(str(row["Gaya Coulomb F (N) [Isi]"]).replace(",", ".").replace("N", "").strip())
                    if abs(val_f - kunci_t1_F[idx]) <= 1.5:
                        skor_lkpd += 5
                        status_f = "✅ Benar"
                    else:
                        status_f = f"❌ Salah (Input: {val_f} N | Kunci: {kunci_t1_F[idx]} N)"
                except ValueError:
                    status_f = "❌ Kosong/Bukan angka"

                val_sifat = str(row["Sifat Interaksi [Isi]"]).lower()
                if kunci_t1_sifat[idx] in val_sifat:
                    skor_lkpd += 5
                    status_s = "✅ Benar"
                else:
                    status_s = f"❌ Salah (Input: '{row['Sifat Interaksi [Isi]']}' | Kunci: {kunci_t1_sifat[idx].capitalize()})"

                detail_penilaian_lkpd.append(f"Kegiatan 1 - Percobaan {idx+1}: Gaya [{status_f}] | Interaksi [{status_s}]")

            for idx, row in hasil_tabel2.iterrows():
                try:
                    val_f2 = float(str(row["Gaya Coulomb F (N) [Isi]"]).replace(",", ".").replace("N", "").strip())
                    if abs(val_f2 - kunci_t2_F[idx]) <= 1.5:
                        skor_lkpd += 5
                        status_f2 = "✅ Benar"
                    else:
                        status_f2 = f"❌ Salah (Input: {val_f2} N | Kunci: {kunci_t2_F[idx]} N)"
                except ValueError:
                    status_f2 = "❌ Kosong/Bukan angka"

                val_arah = str(row["Perubahan Gaya (Makin Besar/Kecil) [Isi]"]).lower()
                if kunci_t2_arah[idx] in val_arah:
                    skor_lkpd += 5
                    status_a2 = "✅ Benar"
                else:
                    status_a2 = f"❌ Salah (Input: '{row['Perubahan Gaya (Makin Besar/Kecil) [Isi]']}' | Kunci: Makin {kunci_t2_arah[idx]})"

                detail_penilaian_lkpd.append(f"Kegiatan 2 - Percobaan {idx+1}: Gaya [{status_f2}] | Perubahan [{status_a2}]")

            poin_esai = 0
            if len(jawab_1.strip()) >= 15:
                poin_esai += 7
            if len(jawab_2.strip()) >= 15:
                poin_esai += 7
            if len(jawab_3.strip()) >= 15:
                poin_esai += 6
            skor_lkpd += poin_esai

            data_kiriman = {
                "Nama Siswa": nama_siswa.strip(),
                "Kelas": kelas_siswa.strip(),
                "Skor Tabel (80)": skor_lkpd - poin_esai,
                "Skor Esai (20)": poin_esai,
                "Total Skor LKPD (100)": skor_lkpd,
                "Tabel 1": hasil_tabel1.copy(),
                "Tabel 2": hasil_tabel2.copy(),
                "Detail Koreksi": detail_penilaian_lkpd,
                "Jawaban 1": jawab_1.strip() if jawab_1.strip() else "- Tidak diisi -",
                "Jawaban 2": jawab_2.strip() if jawab_2.strip() else "- Tidak diisi -",
                "Jawaban 3": jawab_3.strip() if jawab_3.strip() else "- Tidak diisi -"
            }
            st.session_state.rekap_lkpd_siswa.append(data_kiriman)

            st.success(f"✅ Terima kasih, **{nama_siswa} ({kelas_siswa})**. Jawaban LKPD Digital kamu sudah tersimpan dan terkirim ke guru.")
            st.info("Silakan lanjut ke bagian **6. Contoh & Latihan Soal** untuk mengerjakan soal evaluasi.")

    st.write("")
    col_k1, col_k2, col_k3 = st.columns([1, 2, 1])
    with col_k1:
        if st.button("⬅ Simulasi Interaktif"):
            pindah_halaman("4. Simulasi Interaktif")
            st.rerun()
    with col_k3:
        if st.button("Lanjut Contoh & Latihan Soal ➔"):
            pindah_halaman("6. Contoh & Latihan Soal")
            st.rerun()


# ==============================================================================
# 6. CONTOH & LATIHAN SOAL
# ==============================================================================
elif st.session_state.halaman_aktif == "6. Contoh & Latihan Soal":
    st.markdown("""
    <div class="hero-card" style="padding: 1.8rem; text-align: left;">
        <div class="badge-sapaan">🎯 Bagian 6 • Evaluasi Pemahaman</div>
        <div class="judul-utama" style="font-size: 2rem; margin-bottom: 0.4rem;">Contoh & Latihan Soal Hukum Coulomb</div>
        <p style="color: #cbd5e1; margin: 0;">
            Pelajari contoh penyelesaian soal berikut, lalu kerjakan 10 soal latihan pilihan ganda untuk mengukur pemahamanmu.
        </p>
    </div>
    """, unsafe_allow_html=True)

    tab_contoh, tab_latihan = st.tabs([
        "📘 Contoh Soal & Pembahasan",
        "✍️ Latihan Soal (10 Nomor)"
    ])

    with tab_contoh:
        st.markdown("""
        <div class="materi-card">
            <div class="materi-title">📌 Contoh Soal 1: Menghitung Besar & Arah Gaya Coulomb</div>
            <p style="color: #e2e8f0; line-height: 1.7;">
                Dua buah benda bermuatan listrik masing-masing <b>q₁ = +4 μC</b> dan <b>q₂ = −6 μC</b> terpisah di udara pada jarak <b>3 cm</b>. 
                Jika konstanta Coulomb <b>k = 9 × 10⁹ N·m²/C²</b>, tentukan besar dan jenis gaya Coulomb yang terjadi antara kedua muatan tersebut!
            </p>
        </div>
        """, unsafe_allow_html=True)

        with st.expander("🔍 Lihat Pembahasan Contoh Soal 1", expanded=True):
            st.markdown("""
            **1. Diketahui:**
            * $q_1 = +4\\ \\mu\\text{C} = 4 \\times 10^{-6}\\ \\text{C}$
            * $q_2 = -6\\ \\mu\\text{C} = -6 \\times 10^{-6}\\ \\text{C}$
            * $r = 3\\ \\text{cm} = 3 \\times 10^{-2}\\ \\text{m}$
            * $k = 9 \\times 10^9\\ \\text{N}\\cdot\\text{m}^2/\\text{C}^2$

            **2. Ditanya:**
            Besar Gaya Coulomb ($F$) dan jenis interaksinya?

            **3. Penyelesaian:**
            """)
            st.latex(r"F = k \frac{|q_1 \cdot q_2|}{r^2}")
            st.latex(r"F = (9 \times 10^9) \frac{|(4 \times 10^{-6}) \cdot (-6 \times 10^{-6})|}{(3 \times 10^{-2})^2}")
            st.latex(r"F = (9 \times 10^9) \frac{24 \times 10^{-12}}{9 \times 10^{-4}} = 24 \times 10^{1} = 240\ \text{N}")
            st.success("✅ **Jadi,** besar gaya Coulomb yang bekerja adalah **240 N** dengan arah **tarik-menarik** karena kedua muatan berlawanan tanda (+ dan −).")

        st.write("")

        st.markdown("""
        <div class="materi-card">
            <div class="materi-title">📌 Contoh Soal 2: Pengaruh Perubahan Jarak Antarmuatan</div>
            <p style="color: #e2e8f0; line-height: 1.7;">
                Dua muatan sejenis terpisah pada jarak r dan mengalami gaya tolak-menolak sebesar <b>36 N</b>. 
                Jika jarak kedua muatan dijauhkan menjadi <b>3 kali semula</b> (3r), berapakah besar gaya tolak-menolak yang dialami kedua muatan sekarang?
            </p>
        </div>
        """, unsafe_allow_html=True)

        with st.expander("🔍 Lihat Pembahasan Contoh Soal 2"):
            st.markdown("""
            **1. Diketahui:**
            * Gaya awal ($F_1$) = $36\\ \\text{N}$ pada jarak $r_1 = r$
            * Jarak akhir ($r_2$) = $3r$

            **2. Perbandingan Gaya Coulomb:**
            Gaya Coulomb berbanding terbalik dengan kuadrat jarak ($F \\propto \\frac{1}{r^2}$):
            """)
            st.latex(r"\frac{F_2}{F_1} = \left(\frac{r_1}{r_2}\right)^2")
            st.latex(r"\frac{F_2}{36} = \left(\frac{r}{3r}\right)^2 = \left(\frac{1}{3}\right)^2 = \frac{1}{9}")
            st.latex(r"F_2 = \frac{36}{9} = 4\ \text{N}")
            st.success("✅ **Jadi,** saat jarak diperbesar 3 kali lipat, gaya tolak-menolaknya berkurang menjadi **4 N**.")

    with tab_latihan:
        st.markdown("""
        <div class="materi-card" style="margin-bottom: 1.2rem;">
            <div class="materi-title">🧠 Latihan Soal Pilihan Ganda (10 Nomor)</div>
            <p style="color: #cbd5e1; font-size: 0.92rem; margin: 0;">
                Pilihlah satu jawaban yang paling tepat pada setiap nomor (bobot 10 poin per soal), kemudian klik tombol <b>Kumpulkan & Lihat Skor Akhir</b>.
            </p>
        </div>
        """, unsafe_allow_html=True)

        bank_soal_pg = [
            {
                "nomor": 1,
                "pertanyaan": "Sebuah penggaris plastik yang digosokkan pada rambut kering dapat menarik potongan kertas kecil yang netral. Peristiwa ini terjadi karena penggaris plastik mengalami perpindahan muatan sehingga...",
                "opsi": [
                    "A. Kelebihan proton sehingga bermuatan positif",
                    "B. Kekurangan elektron sehingga bermuatan positif",
                    "C. Kelebihan elektron sehingga bermuatan negatif",
                    "D. Kekurangan proton sehingga bermuatan negatif",
                    "E. Jumlah proton dan elektronnya tetap seimbang"
                ],
                "kunci": "C. Kelebihan elektron sehingga bermuatan negatif",
                "pembahasan": "Saat penggaris plastik digosokkan pada rambut kering, elektron dari rambut berpindah ke penggaris plastik sehingga penggaris kelebihan elektron dan bermuatan negatif."
            },
            {
                "nomor": 2,
                "pertanyaan": "Terdapat empat benda bermuatan listrik A, B, C, dan D. Benda A menarik B, B menolak C, dan C menarik D. Jika benda D bermuatan positif (+), maka jenis muatan benda A, B, dan C berturut-turut adalah...",
                "opsi": [
                    "A. Positif, negatif, negatif",
                    "B. Negatif, positif, positif",
                    "C. Positif, positif, negatif",
                    "D. Negatif, negatif, positif",
                    "E. Positif, negatif, positif"
                ],
                "kunci": "A. Positif, negatif, negatif",
                "pembahasan": "Diketahui D (+). Karena C menarik D (+), maka C (−). Karena B menolak C (−), maka B (−). Karena A menarik B (−), maka A (+)."
            },
            {
                "nomor": 3,
                "pertanyaan": "Pernyataan berikut yang paling tepat menyatakan bunyi Hukum Coulomb adalah...",
                "opsi": [
                    "A. Gaya listrik berbanding terbalik dengan besar masing-masing muatan",
                    "B. Gaya listrik berbanding lurus dengan kuadrat jarak antarmuatan",
                    "C. Gaya listrik berbanding lurus dengan perkalian kedua muatan dan berbanding terbalik dengan jaraknya",
                    "D. Gaya listrik berbanding lurus dengan perkalian kedua muatan dan berbanding terbalik dengan kuadrat jaraknya",
                    "E. Gaya listrik tidak dipengaruhi oleh medium di antara kedua muatan"
                ],
                "kunci": "D. Gaya listrik berbanding lurus dengan perkalian kedua muatan dan berbanding terbalik dengan kuadrat jaraknya",
                "pembahasan": "Sesuai persamaan F = k |q₁·q₂| / r², gaya Coulomb sebanding dengan hasil kali besar kedua muatan (q₁ dan q₂) dan berbanding terbalik dengan kuadrat jaraknya (r²)."
            },
            {
                "nomor": 4,
                "pertanyaan": "Dua muatan listrik q₁ dan q₂ terpisah pada jarak r sehingga menghasilkan gaya tolak-menolak sebesar F. Jika besar masing-masing muatan diperbesar menjadi 2 kali semula pada jarak yang tetap, maka besar gaya Coulombnya sekarang menjadi...",
                "opsi": [
                    "A. 1/4 F",
                    "B. 1/2 F",
                    "C. 2 F",
                    "D. 4 F",
                    "E. 8 F"
                ],
                "kunci": "D. 4 F",
                "pembahasan": "Gaya F sebanding dengan q₁ × q₂. Jika q₁' = 2q₁ dan q₂' = 2q₂, maka F' = (2 × 2) F = 4F."
            },
            {
                "nomor": 5,
                "pertanyaan": "Dua muatan titik sejenis terpisah pada jarak r mengalami gaya tolak-menolak sebesar 80 N. Jika jarak antara kedua muatan diperbesar menjadi 2 kali semula, maka gaya tolak-menolaknya menjadi...",
                "opsi": [
                    "A. 10 N",
                    "B. 20 N",
                    "C. 40 N",
                    "D. 160 N",
                    "E. 320 N"
                ],
                "kunci": "B. 20 N",
                "pembahasan": "F₂ / F₁ = (r₁ / r₂)² = (r / 2r)² = 1/4. Maka F₂ = 1/4 × 80 N = 20 N."
            },
            {
                "nomor": 6,
                "pertanyaan": "Dua buah muatan listrik masing-masing sebesar q₁ = +4 μC dan q₂ = −2 μC terpisah di udara pada jarak 2 cm (k = 9 × 10⁹ N·m²/C²). Besar dan jenis gaya listrik yang bekerja pada kedua muatan tersebut adalah...",
                "opsi": [
                    "A. 90 N, tolak-menolak",
                    "B. 90 N, tarik-menarik",
                    "C. 180 N, tolak-menolak",
                    "D. 180 N, tarik-menarik",
                    "E. 360 N, tarik-menarik"
                ],
                "kunci": "D. 180 N, tarik-menarik",
                "pembahasan": "F = (9×10⁹) × (4×10⁻⁶ × 2×10⁻⁶) / (2×10⁻²)² = (72×10⁻³) / (4×10⁻⁴) = 180 N. Karena muatan berlawanan tanda (+ dan −), jenis gayanya adalah tarik-menarik."
            },
            {
                "nomor": 7,
                "pertanyaan": "Dua buah muatan sejenis masing-masing q₁ = +3 μC dan q₂ = +6 μC terpisah pada jarak 3 cm di ruang hampa. Besar gaya tolak-menolak yang dialami kedua muatan adalah...",
                "opsi": [
                    "A. 18 N",
                    "B. 54 N",
                    "C. 180 N",
                    "D. 540 N",
                    "E. 1.800 N"
                ],
                "kunci": "C. 180 N",
                "pembahasan": "F = (9×10⁹) × (3×10⁻⁶ × 6×10⁻⁶) / (3×10⁻²)² = (162×10⁻³) / (9×10⁻⁴) = 180 N."
            },
            {
                "nomor": 8,
                "pertanyaan": "Pada percobaan simulasi Hukum Coulomb dengan besar muatan q₁ dan q₂ dibuat tetap, jika jarak antarmuatan r terus diperbesar, maka bentuk grafik hubungan Gaya Coulomb (F) terhadap jarak (r) adalah...",
                "opsi": [
                    "A. Garis lurus mendatar (konstan)",
                    "B. Garis lurus naik ke kanan atas (linear)",
                    "C. Garis lurus turun ke kanan bawah",
                    "D. Kurva melengkung turun tajam mendekati sumbu mendatar (berbanding terbalik kuadrat)",
                    "E. Kurva melengkung naik ke atas secara eksponensial"
                ],
                "kunci": "D. Kurva melengkung turun tajam mendekati sumbu mendatar (berbanding terbalik kuadrat)",
                "pembahasan": "Karena F berbanding terbalik dengan r² (F ∝ 1/r²), grafik F terhadap r berbentuk kurva melengkung yang menurun tajam seiring bertambahnya jarak r."
            },
            {
                "nomor": 9,
                "pertanyaan": "Dua muatan listrik q₁ dan q₂ terpisah pada jarak 6 cm mengalami gaya tarik-menarik sebesar 10 N. Agar gaya tarik-menariknya meningkat menjadi 40 N, maka jarak kedua muatan harus diubah menjadi...",
                "opsi": [
                    "A. 1,5 cm",
                    "B. 3,0 cm",
                    "C. 12,0 cm",
                    "D. 24,0 cm",
                    "E. 36,0 cm"
                ],
                "kunci": "B. 3,0 cm",
                "pembahasan": "F₂ / F₁ = (r₁ / r₂)² → 40 / 10 = (6 / r₂)² → 4 = (6 / r₂)² → 2 = 6 / r₂ → r₂ = 3,0 cm."
            },
            {
                "nomor": 10,
                "pertanyaan": "Dua muatan identik (q₁ = q₂ = q) terpisah di udara pada jarak 30 cm dan saling tolak-menolak dengan gaya sebesar 0,9 N. Besar masing-masing muatan q tersebut adalah...",
                "opsi": [
                    "A. 1 μC",
                    "B. 2 μC",
                    "C. 3 μC",
                    "D. 6 μC",
                    "E. 9 μC"
                ],
                "kunci": "C. 3 μC",
                "pembahasan": "0,9 = (9×10⁹ × q²) / (0,3)² → 0,9 × 0,09 = 9×10⁹ × q² → q² = 0,081 / (9×10⁹) = 9×10⁻¹² → q = 3×10⁻⁶ C = 3 μC."
            }
        ]

        with st.form("form_latihan_pg"):
            nama_latihan = st.text_input("Nama Lengkap Siswa:", placeholder="Masukkan nama lengkapmu...")
            st.write("")
            jawaban_pg_user = {}

            for item in bank_soal_pg:
                st.markdown(f"""
                <div style="background: rgba(88, 28, 135, 0.18); border-left: 3px solid #c084fc; padding: 10px 14px; border-radius: 8px; margin-bottom: 6px;">
                    <span style="font-size: 0.78rem; color: #e879f9; font-weight: 700;">SOAL NOMOR {item['nomor']}</span>
                    <p style="color: #f8fafc; margin: 4px 0 0 0; line-height: 1.6;">{item['pertanyaan']}</p>
                </div>
                """, unsafe_allow_html=True)

                jawaban_pg_user[item["nomor"]] = st.radio(
                    f"Pilihan Nomor {item['nomor']}:",
                    item["opsi"],
                    index=None,
                    key=f"pg_{item['nomor']}",
                    label_visibility="collapsed"
                )
                st.write("")

            submit_pg = st.form_submit_button("📋 Kumpulkan & Lihat Skor Akhir")

        if submit_pg:
            belum_dijawab = [no for no, ans in jawaban_pg_user.items() if ans is None]
            if belum_dijawab:
                st.warning(f"⚠️ Soal nomor **{', '.join(map(str, belum_dijawab))}** belum dijawab. Silakan lengkapi semua nomor terlebih dahulu.")
            else:
                jumlah_benar = 0
                for item in bank_soal_pg:
                    if jawaban_pg_user[item["nomor"]] == item["kunci"]:
                        jumlah_benar += 1

                skor_akhir_pg = jumlah_benar * 10
                if skor_akhir_pg >= 80:
                    st.balloons()

                predikat = "Sangat Baik 🌟" if skor_akhir_pg >= 80 else ("Baik 👍" if skor_akhir_pg >= 70 else "Perlu Mengulang Materi 📖")

                st.markdown(f"""
                <div class="hero-card" style="padding: 1.5rem; margin-top: 1rem;">
                    <div class="badge-sapaan">✅ Hasil Evaluasi • {nama_latihan if nama_latihan.strip() else 'Siswa'}</div>
                    <div class="judul-utama" style="font-size: 2.2rem;">Skor Akhir: {skor_akhir_pg} / 100</div>
                    <p style="color: #e9d5ff; font-weight: 600; margin: 0;">Jawaban Benar: {jumlah_benar} dari 10 Soal • Kategori: {predikat}</p>
                </div>
                """, unsafe_allow_html=True)

                with st.expander("🔎 Lihat Koreksi & Pembahasan Soal", expanded=True):
                    for item in bank_soal_pg:
                        no = item["nomor"]
                        ans_user = jawaban_pg_user[no]
                        is_correct = (ans_user == item["kunci"])

                        if is_correct:
                            st.success(f"**Soal {no}: BENAR (+10 Poin)**\n\nJawabanmu: `{ans_user}`\n\n*Pembahasan:* {item['pembahasan']}")
                        else:
                            st.error(f"**Soal {no}: SALAH (0 Poin)**\n\nJawabanmu: `{ans_user}` | Kunci Jawaban: `{item['kunci']}`\n\n*Pembahasan:* {item['pembahasan']}")

                rekap_pg = f"=== HASIL LATIHAN SOAL HUKUM COULOMB ===\nNama Siswa  : {nama_latihan if nama_latihan.strip() else '-'}\nJumlah Benar: {jumlah_benar} / 10\nSkor Akhir  : {skor_akhir_pg} / 100 ({predikat})\n\n"
                for item in bank_soal_pg:
                    no = item["nomor"]
                    status = "BENAR" if jawaban_pg_user[no] == item["kunci"] else "SALAH"
                    rekap_pg += f"No {no} [{status}] | Jawaban Siswa: {jawaban_pg_user[no]} | Kunci: {item['kunci']}\n"

                st.download_button(
                    label="📥 Unduh Bukti Skor Latihan (.txt)",
                    data=rekap_pg,
                    file_name=f"Skor_Latihan_Hukum_Coulomb_{skor_akhir_pg}.txt",
                    mime="text/plain"
                )

    st.write("")
    col_l1, col_l2, col_l3 = st.columns([1, 2, 1])
    with col_l1:
        if st.button("⬅ LKPD Digital"):
            pindah_halaman("5. LKPD Digital")
            st.rerun()
    with col_l3:
        if st.button("🏠 Kembali ke Beranda"):
            pindah_halaman("1. Halaman Beranda")
            st.rerun()


# ==============================================================================
# PANEL KHUSUS GURU: REKAP & PENILAIAN LKPD SISWA
# ==============================================================================
elif st.session_state.halaman_aktif == "🔐 Panel Rekap Guru":
    st.markdown("""
    <div class="hero-card" style="padding: 1.8rem; text-align: left;">
        <div class="badge-sapaan">🔐 Akses Khusus Guru • Rekap LKPD</div>
        <div class="judul-utama" style="font-size: 2rem; margin-bottom: 0.4rem;">Panel Rekap & Penilaian LKPD Siswa</div>
        <p style="color: #cbd5e1; margin: 0;">
            Masukkan PIN Guru untuk memeriksa rekapan tabel pengamatan, jawaban diskusi, dan nilai LKPD siswa.
        </p>
    </div>
    """, unsafe_allow_html=True)

    pin_guru = st.text_input("Masukkan PIN Guru:", type="password", placeholder="PIN Default: 1234")

    if pin_guru == "1234":
        st.success("🔓 Akses Guru Berhasil.")
        daftar_rekap = st.session_state.rekap_lkpd_siswa

        if len(daftar_rekap) == 0:
            st.info("📭 Belum ada siswa yang mengumpulkan LKPD Digital pada sesi ini.")
        else:
            st.markdown(f"### 📊 Daftar Nilai LKPD ({len(daftar_rekap)} Siswa)")

            df_ringkasan = pd.DataFrame([
                {
                    "No": i + 1,
                    "Nama Siswa": d["Nama Siswa"],
                    "Kelas": d["Kelas"],
                    "Skor Tabel (80)": d["Skor Tabel (80)"],
                    "Skor Esai (20)": d["Skor Esai (20)"],
                    "Total Nilai LKPD (100)": d["Total Skor LKPD (100)"]
                }
                for i, d in enumerate(daftar_rekap)
            ])
            st.dataframe(df_ringkasan, use_container_width=True, hide_index=True)

            csv_rekap = df_ringkasan.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="📥 Unduh Rekap Nilai Kelas (.csv)",
                data=csv_rekap,
                file_name="Rekap_Nilai_LKPD_Hukum_Coulomb.csv",
                mime="text/csv"
            )

            st.divider()
            st.markdown("### 🔎 Rincian Jawaban Per Siswa")

            for i, d in enumerate(daftar_rekap):
                with st.expander(f"#{i+1} • {d['Nama Siswa']} ({d['Kelas']}) — Total Nilai: {d['Total Skor LKPD (100)']} / 100", expanded=(i == len(daftar_rekap) - 1)):
                    c_g1, c_g2, c_g3 = st.columns(3)
                    c_g1.metric("Total Nilai LKPD", f"{d['Total Skor LKPD (100)']} / 100")
                    c_g2.metric("Skor Tabel Percobaan", f"{d['Skor Tabel (80)']} / 80")
                    c_g3.metric("Skor Jawaban Diskusi", f"{d['Skor Esai (20)']} / 20")

                    st.markdown("**1. Hasil Koreksi Tabel Pengamatan:**")
                    for baris in d["Detail Koreksi"]:
                        st.write(f"• {baris}")

                    st.markdown("**2. Jawaban Pertanyaan Diskusi & Kesimpulan:**")
                    st.write(f"- **Pertanyaan 1 (Pengaruh Muatan q₁ & q₂):** {d['Jawaban 1']}")
                    st.write(f"- **Pertanyaan 2 (Pengaruh Jarak r):** {d['Jawaban 2']}")
                    st.write(f"- **Kesimpulan Akhir:** {d['Jawaban 3']}")

    elif pin_guru != "":
        st.error("❌ PIN Guru salah. Silakan masukkan PIN yang benar (Default: 1234).")