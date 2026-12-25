"""Model propagasi COST-231 Hata untuk jaringan seluler 1800 MHz dan radius cakupan."""
import numpy as np

def a_mobile(hr_m, freq_mhz=1800.0):
    return (1.1 * np.log10(freq_mhz) - 0.7) * hr_m - (1.56 * np.log10(freq_mhz) - 0.8)


def path_loss_db(d_km, freq_mhz=1800.0, hb_m=30.0, hr_m=1.5):
    """COST-231 Hata (area urban/suburban Indonesia). d_km minimal 0.1 km."""
    d = np.maximum(d_km, 0.1)
    return (46.3 + 33.9 * np.log10(freq_mhz) - 13.82 * np.log10(hb_m) - a_mobile(hr_m, freq_mhz)
            + (44.9 - 6.55 * np.log10(hb_m)) * np.log10(d))


def max_allowable_path_loss(tx_power_dbm=43.0, antenna_gain_dbi=15.0, receiver_gain_dbi=0.0, threshold_dbm=-100.0):
    return tx_power_dbm + antenna_gain_dbi + receiver_gain_dbi - threshold_dbm


def coverage_radius_km(freq_mhz=1800.0, hb_m=30.0, hr_m=1.5, tx_power_dbm=43.0, antenna_gain_dbi=15.0, threshold_dbm=-100.0):
    pl_max = max_allowable_path_loss(tx_power_dbm, antenna_gain_dbi, 0.0, threshold_dbm)
    slope = 44.9 - 6.55 * np.log10(hb_m)
    intercept = 46.3 + 33.9 * np.log10(freq_mhz) - 13.82 * np.log10(hb_m) - a_mobile(hr_m, freq_mhz)
    return float(10 ** ((pl_max - intercept) / slope))


def haversine_km(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = np.radians(lat1), np.radians(lat2)
    dp = np.radians(np.asarray(lat2) - lat1); dl = np.radians(np.asarray(lon2) - lon1)
    a = np.sin(dp / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2) ** 2
    return 2 * r * np.arcsin(np.sqrt(a))


if __name__ == "__main__":
    print("path loss 5 km (dB):", round(float(path_loss_db(5.0)), 2))
    print("radius cakupan BTS (km):", round(coverage_radius_km(), 2))
