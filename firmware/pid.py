class PIDController:
    def __init__(self, kp, ki, kd):
        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.integral = 0
        self.previous_error = 0

    def compute(self, setpoint, measurement, dt):
        if dt <= 0:
            raise ValueError("dt harus lebih besar dari 0")

        error = setpoint - measurement

        derivative = (error - self.previous_error) / dt

        # Hitung kandidat nilai integral
        integral_candidate = self.integral + error * dt

        # Hitung output menggunakan kandidat integral
        raw_output = (
            self.kp * error
            + self.ki * integral_candidate
            + self.kd * derivative
        )

        # Anti-windup: hentikan integrasi jika saturasi
        # dan error mendorong output semakin jauh dari batas
        if (raw_output > 100 and error > 0) or \
           (raw_output < -100 and error < 0):

            raw_output = (
                self.kp * error
                + self.ki * self.integral
                + self.kd * derivative
            )

        else:
            self.integral = integral_candidate

        self.previous_error = error

        # Output saturation
        output = max(-100, min(100, raw_output))

        return output