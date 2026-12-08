# PID Controller

## Deskripsi
Program ini merupakan implementasi sederhana PID (Proportional, Integral, Derivative) Controller menggunakan Python.

PID Controller digunakan untuk menghasilkan output berdasarkan selisih antara nilai target (*setpoint*) dan nilai pengukuran (*measurement*).

## Parameter PID
- `kp`: Konstanta Proportional.
- `ki`: Konstanta Integral.
- `kd`: Konstanta Derivative.

## Fitur
- Perhitungan PID Controller.
- Validasi nilai delta time (`dt`).
- Pembatasan output (*output saturation*) pada rentang -100 hingga 100.

## Cara Penggunaan

```python
from pid import PIDController

pid = PIDController(kp=1.0, ki=0.1, kd=0.01)

output = pid.compute(
    setpoint=100,
    measurement=80,
    dt=0.1
)

print("PID Output:", output)
```
