"""
Sistem Evaluasi Keputusan Kredit Otomatis (Modular & Secure Decision Engine)
Dibuat dengan gaya Lego Master - Sangat modular, aman, dan mudah dikembangkan.
"""

from typing import Dict, Any, Tuple

class ProfilKeuangan:
    """Representasi data keuangan nasabah yang terenkapsulasi."""
    def __init__(self, pendapatan_bulanan: float, skor_kredit: int, rasio_utang: float):
        self.pendapatan_bulanan = pendapatan_bulanan
        self.skor_kredit = skor_kredit
        self.rasio_utang = rasio_utang  # Rasio utang dibanding pendapatan (0.0 - 1.0)

    def validasi_data(self) -> bool:
        """Memastikan semua data input valid secara logika."""
        return (
            self.pendapatan_bulanan >= 0 
            and 300 <= self.skor_kredit <= 850 
            and 0.0 <= self.rasio_utang <= 2.0
        )


class EvaluatorKredit:
    """Mesin pengambil keputusan berbasis aturan percabangan yang modular."""
    
    @staticmethod
    def evaluasi_skor_kredit(skor: int) -> str:
        """Mengevaluasi kelayakan berdasarkan skor FICO."""
        if skor >= 720:
            return "SANGAT_BAIK"
        elif skor >= 630:
            return "CUKUP"
        else:
            return "BERISIKO"

    @staticmethod
    def evaluasi_rasio_utang(rasio: float) -> str:
        """Mengevaluasi tingkat beban utang nasabah."""
        if rasio <= 0.3:
            return "AMAN"
        elif rasio <= 0.5:
            return "PERINGATAN"
        else:
            return "BAHAYA"

    def proses_keputusan(self, profil: ProfilKeuangan) -> Tuple[str, str]:
        """
        Mengambil keputusan akhir menggunakan percabangan modular yang elegan.
        Mengembalikan status keputusan dan rekomendasi tindakan.
        """
        if not profil.validasi_data():
            return "ERROR", "Data profil keuangan tidak valid atau di luar jangkauan aman."

        status_kredit = self.evaluasi_skor_kredit(profil.skor_kredit)
        status_utang = self.evaluasi_rasio_utang(profil.rasio_utang)

        # Percabangan Logika Utama (Decision Matrix)
        if status_kredit == "SANGAT_BAIK" and status_utang == "AMAN":
            return "DISETUJUI_OTOMATIS", "Selamat! Pengajuan Anda disetujui dengan bunga terendah."
        
        elif status_kredit == "SANGAT_BAIK" and status_utang == "PERINGATAN":
            return "BUTUH_TINJAUAN_MANUAL", "Pengajuan disetujui bersyarat. Diperlukan jaminan tambahan."
            
        elif status_kredit == "CUKUP" and status_utang != "BAHAYA":
            if profil.pendapatan_bulanan > 10000000:  # Tambahan syarat pendapatan jika skor cukup
                return "DISETUJUI_BERSYARAT", "Disetujui dengan batas kredit yang disesuaikan."
            return "DITOLAK", "Pendapatan bulanan kurang mencukupi untuk kategori skor kredit Anda."
            
        else:
            # Jika skor kredit BERISIKO atau rasio utang BAHAYA
            return "DITOLAK", "Maaf, profil risiko Anda terlalu tinggi untuk saat ini."


def main():
    print("=== SISTEM ANALISIS KREDIT OTOMATIS ===")
    
    # Contoh Simulasi Penggunaan
    contoh_nasabah = ProfilKeuangan(
        pendapatan_bulanan=12000000.0,
        skor_kredit=750,
        rasio_utang=0.25
    )
    
    evaluator = EvaluatorKredit()
    status, pesan = evaluator.proses_keputusan(contoh_nasabah)
    
    print(f"Pendapatan  : Rp{contoh_nasabah.pendapatan_bulanan:,.2f}")
    print(f"Skor Kredit : {contoh_nasabah.skor_kredit}")
    print(f"Rasio Utang : {contoh_nasabah.rasio_utang * 100}%")
    print("-" * 40)
    print(f"STATUS KEPUTUSAN : {status}")
    print(f"REKOMENDASI      : {pesan}")

if __name__ == "__main__":
    main()
