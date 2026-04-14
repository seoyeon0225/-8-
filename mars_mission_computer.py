import platform   # OS, CPU 정보 등 시스템 기본 정보를 가져옴
import json       # 데이터를 JSON 형식으로 변환하기 위함
import os         # 파일 존재 여부 확인 등 운영체제 기능 사용

# 시스템 정보 획득을 위한 외부 라이브러리 필요 
try:
    import psutil    # 실시간 CPU/메모리 사용량을 측정하는 외부 라이브러리
except ImportError:
    psutil = None    # 라이브러리가 없을 경우를 대비한 예외 처리

class MissionComputer:
    def __init__(self):  # 클래스가 생성될 때 가장 먼저 실행되어 설정을 불러옵니다.
        # 보너스 과제: 설정 로드
        self.settings = self._load_settings()

    def _load_settings(self): 
        """setting.txt 파일에서 출력 항목 설정 로드"""
        default_settings = {   # 기본 출력 항목 설정
            "os": True, "os_version": True, "cpu_type": True, 
            "cpu_cores": True, "memory_size": True,
            "cpu_load": True, "memory_load": True
        }

        # 1. 파일이 없으면 기본값을 담은 setting.txt를 새로 만듭니다.
        if not os.path.exists('setting.txt'):
            with open('setting.txt', 'w', encoding='utf-8') as f:
                json.dump(default_settings, f, indent=4)
            return default_settings
        

        # 2. 파일이 있으면 그 내용을 읽어서 설정으로 사용합니다.
        try:
            with open('setting.txt', 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return default_settings

    # --- 여기서부터 추가되는 핵심 메소드 ---

    def get_mission_computer_info(self):
        """운영체제 및 하드웨어 정보를 JSON으로 출력"""
        try:
            info = {
                "운영체계": platform.system(),        # OS 종류 (Windows, Mac 등)
                "운영체계 버전": platform.version(),   # 상세 버전
                "CPU의 타입": platform.processor(),   # CPU 모델명
                "CPU의 코어 수": psutil.cpu_count(logical=False) if psutil else "psutil 필요",   # 실제 물리 코어 개수
                "메모리의 크기": f"{round(psutil.virtual_memory().total / (1024**3), 2)} GB" if psutil else "psutil 필요"
            }
            # JSON 형식으로 출력
            print("\n--- System Information ---")
            print(json.dumps(info, indent=4, ensure_ascii=False))
        except Exception as e:
            print(f"정보 가져오기 실패: {e}")

    def get_mission_computer_load(self):
        """실시간 CPU 및 메모리 부하를 JSON으로 출력"""
        try:
            if not psutil:
                print("psutil 라이브러리가 설치되지 않았습니다.")
                return

            load = {
                # 1초 동안 CPU 사용 변화를 관찰하여 %로 환산
                "CPU 실시간 사용량": f"{psutil.cpu_percent(interval=1)}%",
                # 전체 메모리 중 현재 사용 중인 비율 %
                "메모리 실시간 사용량": f"{psutil.virtual_memory().percent}%"
            }
            # JSON 형식으로 출력
            print("\n--- Real-time Load ---")
            print(json.dumps(load, indent=4, ensure_ascii=False))
        except Exception as e:
            print(f"부하 측정 실패: {e}")

# --- 2. 인스턴스화 및 호출 (수행과제 핵심) ---

# MissionComputer 클래스를 runComputer 라는 이름으로 인스턴스화
runComputer = MissionComputer()

# 메소드들을 호출해서 출력이 잘되는지 확인
runComputer.get_mission_computer_info()
runComputer.get_mission_computer_load()