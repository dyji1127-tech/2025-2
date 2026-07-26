# 다섯개의 행을 우선 입력 받음
a = input()
b = input()
c = input()
d = input()
e = input()

# 각 행을 출력하는데 줄바꿈을 포함하여 출력
print(a,"\n"+b,"\n"+c,"\n"+d,"\n"+e)

# for문을 활용하여 범위를 최대 길이로 설정하기위하여 max함수 사용
for i in range(max(len(a), len(b), len(c), len(d), len(e))):
    if max(len(a), len(b), len(c), len(d), len(e)) <= 15:
        print(a[i] if i < len(a) else "",
          b[i] if i < len(b) else "",
          c[i] if i < len(c) else "",
          d[i] if i < len(d) else "",
          e[i] if i < len(e) else "", sep="", end="")
    else:
        print("글자수가 15자를 초과했습니다.")
        break

# 각 행의 길이를 비교하여 가장 긴 행의 길이를 기준으로 설정
#for문에서 루프의 반복횟수가 각 행의 길이보다 작을 경우 각 행의 i번째 문자를 출력하고 클 경우 아무것도 출력하지 않음
# sep=""를 통해 각 문자 사이에 공백이 없도록 설정하고 end=""를 통해 줄바꿈이 되지 않도록 설정
# 만약 각 행의 길이가 15자를 초과할 경우 "글자수가 15자를 초과했습니다." 출력 후 if문을 종료시켜 버린다.