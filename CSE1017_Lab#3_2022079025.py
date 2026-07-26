import numpy as np
# 넘파이 실행을 위한 모듈 임포트
a = np.random.randint(1,100)
# 1부터 100까지의 정수 중 무작위로 하나의 정수를 변수 a에 저장

def prime_list(a):
    primes = []
    for num in range(2, a + 1):        
        is_prime = True
        # 
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
            # 소수 판별을 위한 내부 반복문 (제곱근까지 검사)
            # 소수가 아니면 is_prime을 False로 설정하고 반복문 종료
        if is_prime:
            primes.append(num)
            # 소수인 경우 리스트에 추가
    return " ".join(map(str, primes))
# 소수 리스트를 문자열로 변환하여 반환

print(a)
print(prime_list(a))
        