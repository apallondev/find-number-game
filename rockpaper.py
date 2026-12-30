import random

belgilar = {
    "1":'✊',
    "2":'✌️',
    "3":"✋"
}
kalitlar = list(belgilar)

print(f"O'yin qoidasi siz kompyuter bilan tosh qaychi qog'oz o'yinini o'ynaysiz\n sizga onson bo'lishi uchun  1 = ✊  2 = ✌️  3 = ✋ raqamlarni ishlating")

def play():
 humanScore = 0
 pcScore = 0
 while True:
  getHumanAnswer = input('Raqamni kiriting\n>>>')
  if getHumanAnswer  not in belgilar:
      print('Iltimos 1 dan 3 gacha son kiriting')
      continue

  getPcAnswer = random.choice(kalitlar)
  human = belgilar[getHumanAnswer]
  pc = belgilar[getPcAnswer]
  

  print(f'Siz = {human}')
  print(f"Kompyuter = {pc}")

  if human == pc:
     print('Durrang')
     continue
    
   
   

  if (human == '✊' and pc == '✌️') or (human =='✌️' and pc == '✋') or (human =='✋' and pc =='✊') :
     print('Siz yutdingiz', end='\n')
     humanScore += 1
  else:
     print('Siz yutqazdingiz') 
     pcScore += 1

  print(f'{humanScore} -- {pcScore}')

  if humanScore == 3 or pcScore == 3:
     if humanScore == 3:
        print('Siz yutdingiz')
     else:
        print('Siz yutqazdingiz') 
     break  

play()















