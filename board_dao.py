import pymysql  ## 내장된 것이 아닌 MySQL에서 가져온 모듈(라이브러리)임.

class BoardDAO:

    def __init__(self):
        self.host = "localhost"  ## IP가 들어가는 자리_spcial host자기자신 IP
        self.user = "board_user"  ## port번호로 찾음(3306_MySQL을 가르키는 포트 기본값)
        self.password = "board1234"
        self.database = "board_db"

    def get_connection(self):    ## main.py와 MySQL 연결
        return pymysql.connect( ##파이썬과 MySQL커넥션
            host=self.host,  ## 메시지를 주고받는 것 함수당 커넥트_실전화기 처럼 연결
            user=self.user,  
            password=self.password,
            database=self.database,
            charset="utf8mb4" ## utf8mb4 이모티콘 코드임
        )
    
    def select_all(self):
        conn = self.get_connection()
        cursor = conn.cursor() ## 아주 유명한 코드
        ## cursor: conn개체 안에서 cursor라는 객체를 만들어서 파이썬 언어를 땅겨옴.

        sql = """
        SELECT *
        FROM board
        ORDER BY id DESC
        """

        cursor.execute(sql)
        result = cursor.fetchall()  ## cursor.fetchall()이 RDBMS테이블을 끌고옴.
        cursor.close()   ## 끌고온 테이블을 파이썬으로 가져오는 원리
        conn.close()  ## 메모리에서 최종적으로 날려줌
                ## cursor 닫고 -> conn 닫는 순서로 실행 필수
        return result