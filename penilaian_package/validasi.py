def validasi_nilai(nilai):
  is_valid = False
  pesan_error = ''
  if nilai >= 0 and nilai <= 100:
    is_valid = True
  else:
    pesan_error = 'Nilai harus berada direntang 0-100'
  return (is_valid, pesan_error)

def validasi_jumlah_siswa(jumlah):
  is_valid = False
  pesan_error = ''
  if jumlah >= 0:
    is_valid = True
  else:
    pesan_error = 'Jumlah siswa tidak boleh kurang dari 0'
  return (is_valid, pesan_error)