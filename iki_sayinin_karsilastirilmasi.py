birincisayi = int(input("Lutfen 1. sayiyi giriniz: "))
ikincisayi = int(input("Lutfen 2. sayiyi giriniz: "))
if birincisayi<ikincisayi:
	print("{} sayisi, {} sayisindan buyuktur.".format(ikincisayi,birincisayi))
elif ikincisayi<birincisayi:
	print("{} sayisi, {} sayisindan kucuktur.".format(ikincisayi,birincisayi))
else:
	print("{} sayisi ve {} sayisi esittir.".format(birincisayi,ikincisayi))