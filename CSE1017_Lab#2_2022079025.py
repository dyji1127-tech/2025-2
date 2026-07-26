import numpy as np
# 넘파이 실행을 위한 모듈 임포트

with open("c:/Users/dyji1/OneDrive/2025 2학기/프로그래밍기초/__pycache__/find_second_max (4).csv", 'r', encoding='utf-8-sig') as file:
    # 절대 경로를 찾아 읽기 모드로 파일 오픈하고 인코딩 설정
    data_array = np.loadtxt(file, delimiter=',', dtype=np.int64)
    # 불러온 데이터를 쉼표 단위로 구분하여 정수형으로 넘파이 배열에 저장
    data_array = data_array.flatten()
    # 2차원 배열을 1차원 배열로 변환
    np.random.shuffle(data_array)
    # 배열의 요소들을 무작위로 섞음
    data_array = data_array.reshape(10, 10)
    # 섞인 1차원 배열을 다시 10x10 2차원 배열로 변환
    sorted_row = np.sort(data_array, axis=None)
    # 배열의 모든 요소를 1차원으로 간주하여 정렬한 새로운 배열 생성
    c = sorted_row[-2]
    # 정렬된 배열에서 두 번째로 큰 값을 변수 c에 저장

print(c)
# 두 번째로 큰 값 출력
print(np.argwhere(data_array == c)[0][0] + 1, np.argwhere(data_array == c)[0][1] + 1)
# 배열에서 두 번째로 큰 값의 위치(행, 열)를 찾아 1부터 시작하는 인덱스로 출력


