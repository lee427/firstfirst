gwamok = []
zumsu = []

for i in range(0,3):
	name = input("과목명을 입력해주세요:")
	score = int(input("점수를 입력해주세요:"))

	while socre < 0 or score > 100:
		print("점수는 0~100사이만 입력가능")
		score = int(input("점수를 다시 입려해주세요:"))

	gwamok.append(name)
	zumsu.append(score)

for i in range(0,3):
	star = round(zumsu[i] / 5)
	print(gwamok[i] + ":", "*" * star + f"({zumsu[i]}점)")
