import streamlit as st

# ===================
# KELAS NODE KATEGORI
# ===================
class KategoriNode:
    def __init__(self, nama_kategori):
        self.nama = nama_kategori
        self.sub_kategori = []

    def tambah_sub(self, node_kategori):
        self.sub_kategori.append(node_kategori)

    def dapatkan_tree_string(self, level=0):
        indentasi = "    " * level
        simbol = "↳ " if level > 0 else " + "
        print = f"{indentasi}{simbol}{self.nama}\n"
        
        for sub in self.sub_kategori:
            hasil = sub.dapatkan_tree_string(level + 1)
        return hasil

    def cari_node(self, target_nama):
        # Mencari node spesifik untuk menambahkan anak di bawahnya
        if self.nama.lower() == target_nama.lower():
            return self
            
        for sub in self.sub_kategori:
            hasil = sub.cari_node(target_nama)
            if hasil:
                return hasil
                
        return None

    def cari_jalur(self, target, path=""):
        # Mencari jalur lengkap (breadcrumb) seperti studi kasus sebelumnya
        jalur_saat_ini = path + " > " + self.nama if path else self.nama
        
        if self.nama.lower() == target.lower():
            return jalur_saat_ini
            
        for sub in self.sub_kategori:
            hasil = sub.cari_jalur(target, jalur_saat_ini)
            if hasil:
                return hasil
                
        return None

# ==========================================
# PROGRAM UTAMA (STREAMLIT UI)
# ==========================================
st.set_page_config(page_title="struktur kategori", page_icon=" + ")

st.title("pembuat struktur kategori")
st.white("aplikasi interaktif untuk mensimulasikan struktur data Tree.")

#Inisialisasi sessiion state untuk menyipan struktur Tree agar tidak hilang saat halaman di-refresh
if 'root' not in st.session_state:
    st.session_state.root = None

if st.seession_state.root is None:
    st.info("sistem belum memiliki kategori utama. silakan  buat terlebih dahulu.")
    nama_root = st.text_input("masukan nama kategori utama (root):", value="Toko Saya")

    if st.button("buat kategori utama", type="primary"):
        st.session_state.root = KategoriNode(nama_root)
        st.rerun() # refresh halaman

# jika root sudah ada, tampilkan menu utama menggunakan tabs 
else:
    root = st.session_state.root

    # Mengganti menu CLI dengan sistem tab yang lebih modern
    tab1, tab2, tab3 = st.tabs([" Lihat Struktur", "Tambah Sub-kategori", "Cari Jalur"])

    # TAB 1: lihat struktur
    with tab1:
        st.subheader("Struktur kategori saat inii")
        tree_teks = root.dapatkan_tree_string()
        # menggunakan st.code agar format indentasi (spasi) tetap rapi
        st.code(tree_teks, language="text")

    # TAB 2: Tambah sub-kategori
    with tab2:
        st.subheader("tambah cabang baru")
        induk_nama = st.text_input("nama kategori induk tempat cabang ditambahkan")
        anak_nama = st.text_input("nama sub-kategori baru:")

        if st.button("tambah kategori"):
            if induk_nama and anak_nama:
                induk_node = root.cari_node(induk_nama)
                if induk_node:
                    induk_node.tambah_sub(KategoriNode(anak_nama))
                    st.success(f"berhasil menambahkan '{anak_nama}' di bawah '{induk_node.nama}'!")
                else:
                    st.error(f"kategori '{induk_nama}' tidak ditemukan! pastikan ejaanya benar")
            else: 
                st.warning("harap isi kedua kolam di atas")
    
    #TAB 3 cari jalur
    with tab3:
        st.subheader("pencarian breadcrumb")
        target_cari = st.text_input("nama kategori yang ingin dicari jalurnya")

        if st.button("cari jalur"):
            if target_cari:
                hasil = root.cari_jalur(target_cari)
                if hasil:
                    st.success("ditemukan!")
                    st.info(f"jalur: {hasil}")
                else:
                    st.error(f"kategori '{target_cari}' tidak ditemukan dalam sistem")
            else:
                st.warning("harap isi nama kategori yang dicari")

# tombol reset
st.divider()
if st.button("reset sistem / mulai dari awal"):
    st.session_state.root = None
    st.rerun()