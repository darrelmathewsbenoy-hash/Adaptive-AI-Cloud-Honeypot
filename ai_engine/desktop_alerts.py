"""Non-blocking, rate-limited Windows desktop alerts for the local lab."""
import sys
import threading
import time

_lock = threading.Lock()
_last = float("-inf")
_active = False
COOLDOWN = 60


def notify_security(message):
    global _last, _active
    if sys.platform != "win32":
        return False
    with _lock:
        now = time.monotonic()
        if _active or now - _last < COOLDOWN:
            return False
        _active = True
        _last = now

    def show():
        global _active
        try:
            import ctypes
            # Warning icon, foreground request and topmost window.
            ctypes.windll.user32.MessageBoxW(
                None, message, "Adaptive AI Cloud Honeypot - Security Alert",
                0x30 | 0x10000 | 0x40000
            )
        except Exception as exc:
            print(f"Desktop alert unavailable: {exc}", flush=True)
        finally:
            with _lock:
                _active = False

    try:
        threading.Thread(target=show, daemon=True).start()
    except RuntimeError:
        with _lock:
            _active = False
        return False
    return True


if __name__ == "__main__":
    notify_security("Test notification. No attack has been detected.")
    # Keep the test process alive until the popup is dismissed.
    while _active:
        time.sleep(0.2)
