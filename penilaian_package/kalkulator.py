def hitung_rata_rata(nilai_list):
  return sum(nilai_list)/len(nilai_list)

def hitung_tertinggi(nilai_list):
  return max(nilai_list)

def hitung_terendah(nilai_list):
  return min(nilai_list)

def hitung_grade(rata_rata):
  if rata_rata > 80:
    return 'A'
  elif rata_rata > 70:
    return 'B'
  elif rata_rata > 60:
    return 'C'
  else:
    return 'D'
