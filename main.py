mevala=("olma","anor","banan","olcha","olma")
print(mevala)
print(mevala[0])
print(mevala[2])
print(mevala[-1])
print(mevala[-3])
print(mevala[1:3])
print(mevala[1:4])
print(mevala[:4])
print(mevala[1:])
print(mevala[:])
print(mevala[1:4:2])
print(mevala[::-1])
print(mevala[::-2])
print(mevala[::-3])
print(mevala[::3])
print(mevala[::2])
#2
topish=mevala.index("banan")
print(topish)
#3
hayvonla = {"mol", "kuchuk", "sigir"}
yangi_hayvonlar = input("hayvon kiriting: ")
hayvonchalar = hayvonla.add(yangi_hayvonlar)
print(hayvonla, yangi_hayvonlar)
#4
son1={1,2,3,4,5}
son2={4,5,6,7,8}
intersection = son1.intersection(son2)
print(intersection)
print(son1.difference(son2))
print(son2.difference(son1))
#5
set_1={1,2,3,4,5}
set_2={1,2,3,4,5}
set_3={1,2,3,4,5}
set_4={1,2,3,4,5}
set_5={1,2,3,4,5}
print(set_1)
print(set_2)
print(set_3)
print(set_4)
print(set_5)
