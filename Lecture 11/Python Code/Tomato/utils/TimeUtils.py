from datetime import datetime


class TimeUtils:

    @staticmethod
    def get_current_time() -> str:
        now = datetime.now()
        return now.strftime("%a %b %d %H:%M:%S %Y")
