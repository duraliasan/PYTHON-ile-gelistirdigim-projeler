import mido

# Müzik notası tanımı
note = mido.Message('note_on', note=69, velocity=64)

# MIDI çıkış cihazını aç
output = mido.open_output()

# Notayı çal
output.send(note)

# Bir süre bekleyin
mido.sleep(2)

# Notayı durdur
note = mido.Message('note_off', note=69)
output.send(note)

# MIDI çıkış cihazını kapat
output.close()