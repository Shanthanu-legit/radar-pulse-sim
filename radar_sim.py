import os
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. Radar System & Target Parameters
# ==========================================
c = 3e8                  # Speed of light (m/s)
fc = 10e9                # Carrier frequency: 10 GHz (X-band radar)
prf = 1000               # Pulse Repetition Frequency (Hz)
fs = 1e6                 # Sampling rate (1 MHz)
pulse_width = 5e-6       # Pulse duration: 5 microseconds

# Simulated Target
true_range = 45000.0     # Target distance: 45 km
target_velocity = 250.0  # Closing speed: 250 m/s (~900 km/h)
noise_level = 0.65       # White Gaussian noise amplitude

# ==========================================
# 2. Core Radar Physics Calculations
# ==========================================
max_unambiguous_range = c / (2 * prf)
round_trip_time = (2 * true_range) / c
wavelength = c / fc
doppler_shift = (2 * target_velocity) / wavelength

print("=== RADAR PULSE SIMULATION ===")
print(f"Carrier Frequency     : {fc / 1e9:.1f} GHz (X-band)")
print(f"Max Unambiguous Range : {max_unambiguous_range / 1000:.1f} km")
print(f"True Target Range     : {true_range / 1000:.1f} km")
print(f"Round-Trip ToF        : {round_trip_time * 1e6:.2f} us")
print(f"Doppler Shift (fd)    : {doppler_shift / 1000:.2f} kHz")

# ==========================================
# 3. Signal Generation & Noise Injection
# ==========================================
t = np.arange(0, 1 / prf, 1 / fs)
range_axis_km = (c * t / 2) / 1000.0

# Create transmitted pulse at t = 0
tx_pulse = np.where(t <= pulse_width, 1.0, 0.0)

# Create delayed echo signal with attenuation
rx_clean = np.where(
    (t >= round_trip_time) & (t <= round_trip_time + pulse_width),
    0.85,
    0.0,
)

# Add Gaussian thermal noise
rng = np.random.default_rng(42)
noise = rng.normal(0, noise_level, size=t.shape)
rx_noisy = rx_clean + noise

# Simple Matched Filter (Cross-correlation with TX pulse shape)
pulse_samples = int(pulse_width * fs)
kernel = np.ones(pulse_samples) / pulse_samples
rx_filtered = np.convolve(rx_noisy, kernel, mode="same")

# Detect peak
peak_idx = np.argmax(rx_filtered)
detected_range_km = range_axis_km[peak_idx]
error_m = abs(detected_range_km * 1000 - true_range)

print(f"Detected Range        : {detected_range_km:.2f} km (Error: {error_m:.1f} m)")

# ==========================================
# 4. Visualization
# ==========================================
os.makedirs("output", exist_ok=True)
fig, axes = plt.subplots(3, 1, figsize=(10, 8), sharex=True)
fig.suptitle(
    f"X-Band Pulsed Radar Simulation | Target: {true_range/1000:.0f} km @ {target_velocity:.0f} m/s",
    fontsize=13,
    fontweight="bold",
)

# Plot 1: TX Pulse
axes[0].plot(range_axis_km, tx_pulse, color="#00d4ff", linewidth=1.5)
axes[0].set_ylabel("TX Amplitude")
axes[0].set_title("Transmitted Radar Pulse (t = 0)")
axes[0].grid(True, alpha=0.3)

# Plot 2: Noisy RX Signal
axes[1].plot(range_axis_km, rx_noisy, color="#ff6b6b", alpha=0.85, linewidth=0.8)
axes[1].set_ylabel("RX + Noise")
axes[1].set_title("Received Signal with Gaussian Thermal Noise")
axes[1].grid(True, alpha=0.3)

# Plot 3: Filtered Echo & Detection
axes[2].plot(range_axis_km, rx_filtered, color="#2ecc71", linewidth=1.5, label="Filtered Signal")
axes[2].axvline(detected_range_km, color="#f1c40f", linestyle="--", linewidth=1.8, label=f"Detected: {detected_range_km:.2f} km")
axes[2].set_ylabel("Filtered Mag")
axes[2].set_xlabel("Range (km)")
axes[2].set_title("Target Detection After Matched Filtering")
axes[2].legend(loc="upper right")
axes[2].grid(True, alpha=0.3)

plt.tight_layout(rect=[0, 0, 1, 0.96])
output_path = "output/radar_simulation.png"
plt.savefig(output_path, dpi=150)
print(f"Saved plot to {output_path}")
plt.show()