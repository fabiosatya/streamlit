import streamlit as st

#=====================================================
#KELAS NODE KATEGORI
#=====================================================
class KategoriNode:    
    def __init__(self, nama_kategori):
        self.nama = nama_kategori
        self.sub_kategori = []

    def tambah_sub(self, node_kategori):
        self.sub_kategori.append(node_kategori)

    def tampilkan_tree_string(self, level=0):
        indentasi = "    " * level
        simbol = "↳ " if level > 0 else "📦 "
        print(f"{indentasi}{simbol}{self.nama}")
        
        for sub in self.sub_kategori:
            sub.tampilkan_tree(level + 1)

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
# PROGRAM UTAMA (INTERAKTIF)
# ==========================================

st.set_page_config(page_title="struktur kategori" , page_icon=" + ")

st.title(" Pembuat Struktur Kategori ")
st.write("Aplikasi intteraktif untuk mensimulasikan struktur data Tree.")

# Inisialisasi session state untuk menyimpan struktur tree agar tidak hilang saat halaman di refresh

if 'root' not in st.session_state: 
    st.session_state.root = None

    #Jika Root belum dibuat, tampilkan form pembuatan Root
    if st.session_state.root is None:
        st.info("Sistem belum memiliki kategori utama. Silahkan buat terlebih dahulu.")
        nama_root = st.text_input("Masukan nama kategori utama (Root):", value="Toko Saya")

        if st.button("Buat Kategori Utama" , type="primary"):
            st.session_state_root = KategoriNode(nama_root)
            st.rerun() #refresh halaman
        
#Jika Root sudah ada, tampilkan Menu Utama menggunakan Tabs
else:
    root = st.session_state.root

    #Mengganti menu CLI dengan sistem Tab yang lebih modern
    tab1, tab2, tab3 = st.tabs([" Lihat struktur" , " Tambah Sub-Kategori" , "  Cari Jalur"])

    #Tab 1: Lihat Struktur
    with tab1:
        st.subheader("Struktur kategori saat ini")
        tree_teks = root.dapatkan_tree_string()
        #Menggunakan st.code agar format indentitas (spasi) tetap rapi
        st.code (tree_teks, language ="text")

    #Tab 2 : Tambah Sub-kategori
    with tab2:
        st.subheader("Tambah Cabang Baru")
        induk_nama = st.text_input ("Nama Kategori Induk tempat cabang ditambahkan:")
        anak_nama = st.text_input("Nama Sub-kategori baru:")

        if st.button("Tambah kategori"):
            if induk_nama and anak_nama:
                induk_node = root.cari_node(induk_nama)
                if induk_node:
                    induk_node.tambah_sub(KategoriNode(anak_nama))
                    st.success(f"Berhasil menambahkan '{anak_nama}'Dibawah '{induk_node.nama}'!")
                else:
                    st.error(f"kategori '{induk_nama}' tidak ditemukan! Pastikan ejaannya benar.")
            else:
                st.warning("Harap isi kedua kolom di atas.")

    #Tab 3: Cari Jalur
    with tab3:
        st.subheader("Pencarian Breadcrumb")
        target_cari = st.text_input("Nama Kategori yabng ingin dicari jalurnya:")

        if st.button("Cari Jalur"):
            if target_cari:
                hasil = root.cari_jalur(target_cari)
                if hasil:
                    st.success("Ditemukan!")
                    st.info(f"Kategori '{target_cari}' tidak ditemukan dalam sistem.")

                else:
                    st.warning("Harap isi nama kategori yang dicari!.")

    # Tombol Reset
    st.divider()
    if st.button("Reset Sistem / Mulai dari awal"):
        st.session_state.root = None
        st.rerun()
        