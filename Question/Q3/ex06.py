# 문제6. 상점 영수증에서는 10% 부가세와 잔돈 등이 인쇄되어 있다. 
# 구입한 상품의 가격과 손님한테 받은 금액을 입력하면 부가세와 잔돈을 출력하는 프로그램을 작성하여 보자. 
# 받은 돈: 10000  상품 가격: 7500  부가세: 750  잔돈: 1750
print('구입한 상품의 가격과 손님한테 받은 금액을 입력하면 부가세와 잔돈을 출력')
price=int(input('가격:'))
cusmo=int(input('받은 돈:'))
vat = int(price * 0.1) #price//10(정수로 떨어짐)
total = price + vat
#change = received - total
print('부가세:',int(price*0.1),'원')
print('잔돈:',int(cusmo-price*1.1),'원')

