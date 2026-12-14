from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from hashlib import sha256
from lxml import etree
from docx import Document

src = Path(r"C:\Users\MyBook Hype AMD\Downloads\Tugas_Praktik_AI_Product_Web_Developer_Isma_Tiara (2).docx")
out = Path(r"C:\Users\MyBook Hype AMD\Documents\Codex\2026-12-14\in\outputs\Tugas_Praktik_AI_Product_Web_Developer_Isma_Tiara_BelajarPas.docx")
out.parent.mkdir(parents=True, exist_ok=True)
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
XML = "{http://www.w3.org/XML/1998/namespace}"

with ZipFile(src, "r") as zin:
    original_parts = {info.filename: sha256(zin.read(info.filename)).hexdigest() for info in zin.infolist()}
    doc_xml = zin.read("word/document.xml")
root = etree.fromstring(doc_xml)
body = root.find(W + "body")
body_paras = body.findall(W + "p")
doc = Document(str(src))
if len(body_paras) != len(doc.paragraphs):
    raise RuntimeError(f"Direct body paragraphs ({len(body_paras)}) do not match python-docx paragraphs ({len(doc.paragraphs)})")

def text_of(p):
    return "".join(p.itertext())

def set_p_text(p, text):
    ppr = p.find(W + "pPr")
    first_run = next((child for child in p if child.tag == W + "r"), None)
    rpr = first_run.find(W + "rPr") if first_run is not None else None
    if first_run is None:
        first_run = etree.Element(W + "r")
        if rpr is not None:
            first_run.append(rpr)
    for child in list(p):
        if child is not ppr and child is not first_run:
            p.remove(child)
    for child in list(first_run):
        if child is not rpr:
            first_run.remove(child)
    t = etree.SubElement(first_run, W + "t")
    t.set(XML + "space", "preserve")
    t.text = text
    if ppr is None:
        p.insert(0, first_run)
    else:
        p.insert(list(p).index(ppr) + 1, first_run)

# Verify all source locators before changing any text.
expected = {
    6: "EMAIL",
    219: "Aplikasi mini BelajarPas belum saya selesaikan.",
    221: "Rencana pengerjaan:",
    237: "Alur pengunjung:",
    259: "Saya belum mencatat waktu pengerjaan secara pasti.",
    273: "",
}
for i, prefix in expected.items():
    actual = text_of(body_paras[i]).strip()
    if prefix and not actual.startswith(prefix):
        raise RuntimeError(f"Locator mismatch at paragraph {i}: {actual[:120]!r}")

replacements = {
    6: "EMAIL\t\t: ismatiarazalianti32@gmail.com",
    219: "Aplikasi mini BelajarPas sudah saya buat. Aplikasi berisi kuis 8 pertanyaan dengan pilihan yang mewakili gaya visual, auditori, dan kinestetik. Setelah menjawab, pengguna mengisi nama dan email sebelum melihat kecenderungan hasil serta tips belajar. Isian hanya diproses di browser dan tidak disimpan ke basis data.",
    221: "Demo aplikasi: https://belajar-pas-gamma.vercel.app/. Aplikasi dibuat sebagai satu halaman dengan HTML, CSS, dan JavaScript, lalu diterbitkan di Vercel. Kode sumber disimpan di repo GitHub privat untuk dokumentasi.",
    237: "Alur pengunjung untuk rencana landing page: membuka halaman, membaca masalah dan manfaat, melihat cara kerja kuis, lalu menekan tombol “Mulai Kuis Sekarang” untuk membuka demo. Tampilan HP direncanakan responsif, memakai satu kolom, teks yang mudah dibaca, dan tombol yang nyaman disentuh. Landing page live belum dibuat; bagian 3B saya kumpulkan sebagai rencana tertulis.",
    256: "Langkah kerja: menentukan alur kuis, menyusun 8 pertanyaan dan tiga kategori, membuat tampilan responsif, menambahkan navigasi serta validasi formulir, lalu menghitung skor dan menampilkan hasil beserta tips. Setelah itu saya menerbitkan demo di Vercel.",
    257: "Prompt utama: “Buat aplikasi web satu halaman berbahasa Indonesia bernama BelajarPas untuk siswa SMA dan mahasiswa. Buat kuis gaya belajar berisi 8 pertanyaan, masing-masing dengan pilihan visual, auditori, atau kinestetik. Hitung skor tiap kategori dan tampilkan hasil serta tips singkat. Minta nama dan email sebelum hasil ditampilkan. Buat tampilan responsif untuk HP. Tidak perlu login, basis data, atau penyimpanan data; proses hasil di browser saja.”",
    258: "Tools: ChatGPT/Codex, HTML, CSS, JavaScript, GitHub, dan Vercel.",
    259: "Tautan demo 3A: https://belajar-pas-gamma.vercel.app/. Aplikasi sudah bisa dicoba dari awal sampai hasil. Nama dan email tidak dikirim atau disimpan.",
    268: "Judul: “Kenali Gaya Belajarmu dengan BelajarPas”. Masalah: siswa SMA dan mahasiswa memiliki kebiasaan memahami materi yang berbeda, sehingga satu metode belajar belum tentu cocok untuk semua orang.",
    269: "Manfaat: pengunjung memperoleh gambaran kecenderungan visual, auditori, atau kinestetik beserta tips belajar singkat yang dapat dicoba.",
    270: "Cara kerja: pengunjung membaca pengantar, menekan tombol “Mulai Kuis Sekarang”, menjawab 8 pertanyaan, mengisi nama dan email, lalu melihat hasil dan tips. Tombol utama pada landing page mengarah ke demo kuis BelajarPas.",
    271: "Alur pengunjung: membuka landing page → membaca masalah dan manfaat → memahami cara kerja → menekan “Mulai Kuis Sekarang” → menjawab kuis → mengisi nama dan email → melihat hasil.",
    272: "Tampilan HP: gunakan satu kolom, ukuran huruf yang nyaman, kontras yang jelas, tombol besar untuk disentuh, dan hindari elemen yang membuat halaman bergeser ke samping. Landing page live (3B+) belum dibuat; rencana tertulis ini memenuhi bagian 3B.",
    297: "Waktu pengerjaan tidak saya catat secara terpisah, jadi saya tidak menyebutkan jumlah jam agar tetap akurat.",
    298: "Tools 3A: ChatGPT/Codex, HTML, CSS, JavaScript, GitHub, dan Vercel. Untuk 3B saya menyusun rencana landing page tertulis.",
    299: "Bagian yang paling mudah adalah menyusun alur dan isi kuis. Bagian yang lebih sulit adalah merancang perhitungan skor dan memastikan setiap jawaban menghasilkan hasil yang sesuai.",
    300: "Aplikasi 3A sudah selesai dan dapat dicoba melalui tautan demo. Landing page live 3B+ belum dikerjakan karena fokus utama saya pada aplikasi wajib; rencana landing page 3B sudah ditulis di atas.",
}
for i, value in replacements.items():
    set_p_text(body_paras[i], value)

# Update the submission table without changing its rows, widths, or cell styling.
body_tables = body.findall(W + "tbl")
if len(body_tables) < 2:
    raise RuntimeError("Submission table was not found")
submit_table = body_tables[1]
rows = submit_table.findall(W + "tr")
def cell_p(row_i, cell_i):
    cells = rows[row_i].findall(W + "tc")
    return cells[cell_i].find(W + "p")
for ri, ci, value in [
    (2, 1, "https://belajar-pas-gamma.vercel.app/ (demo aplikasi 3A)"),
    (3, 1, "Rencana landing page tertulis di bagian 3B. Landing page live belum dibuat."),
    (4, 1, "Tidak ada file tambahan."),
]:
    set_p_text(cell_p(ri, ci), value)

new_xml = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
with ZipFile(src, "r") as zin, ZipFile(out, "w", ZIP_DEFLATED) as zout:
    for info in zin.infolist():
        data = new_xml if info.filename == "word/document.xml" else zin.read(info.filename)
        zout.writestr(info, data)

with ZipFile(out, "r") as zout:
    final_parts = {info.filename: sha256(zout.read(info.filename)).hexdigest() for info in zout.infolist()}
changed = [name for name in original_parts if original_parts[name] != final_parts.get(name)]
extra = [name for name in final_parts if name not in original_parts]
if changed != ["word/document.xml"] or extra:
    raise RuntimeError(f"Unexpected package changes. changed={changed}, extra={extra}")
print(f"Wrote {out}")
print(f"Source SHA-256: {sha256(src.read_bytes()).hexdigest()}")
print(f"Output SHA-256: {sha256(out.read_bytes()).hexdigest()}")
print(f"Changed package parts: {changed}")
print(f"Source section count: {len(doc.sections)}; body paragraphs: {len(doc.paragraphs)}; tables: {len(doc.tables)}")
