function inverseKinematics3DOF(Xe, Ze, L1, L2, L3, Phi) {
  const Xw = Xe - L3 * Math.cos(Phi);
  const Zw = Ze - L3 * Math.sin(Phi);

  const R_Kuadrat = Math.pow(Xw, 2) + Math.pow(Zw, 2);
  const R = Math.sqrt(R_Kuadrat);
  console.log("r kuadrat", R_Kuadrat);
  console.log("r", R);

  if (R > L1 + L2 || R < Math.abs(L1 - L2)) {
    console.error("Posisi target di luar jangkauan (workspace).");
    return null;
  }

  //Hitung Sudut Lutut (Theta 2)
  const cos_Theta2_prime =
    (R_Kuadrat - Math.pow(L1, 2) - Math.pow(L2, 2)) / (2 * L1 * L2);

  console.log("sebelum cos: ", cos_Theta2_prime);

  const Theta2_prime = Math.acos(cos_Theta2_prime);

  console.log("theta sblm dikurangi: ", Theta2_prime);

  const Theta2 = Math.PI - Theta2_prime;

  console.log("Theta 2", Theta2);

  //Hitung Sudut Pinggul (Theta 1)
  const cos_Alpha =
    (R_Kuadrat + Math.pow(L1, 2) - Math.pow(L2, 2)) / (2 * R * L1);
  console.log();

  console.log("atas: ", R_Kuadrat + Math.pow(L1, 2) - Math.pow(L2, 2));
  console.log("bawah: ", 2 * R * L1);

  console.log("cos_Alpha: ", cos_Alpha);

  const cos_Alpha_clamped = Math.max(-1, Math.min(1, cos_Alpha));
  console.log("cos_Alpha_clamped: ", cos_Alpha_clamped);

  const Alpha = Math.acos(cos_Alpha_clamped);

  console.log("alpha : ", Alpha);

  // Sudut Gamma (sudut dari sumbu X ke R)
  const Gamma = Math.atan2(Zw, Xw);

  console.log("Gamma : ", Gamma);

  // Theta1 fix
  const Theta1 = Gamma - Alpha;

  //Hitung angkle (Theta 3)
  const Theta3 = Phi - Theta1 - Theta2;

  return {
    theta1: Theta1, // Pinggul (Hip)
    theta2: Theta2, // Lutut (Knee)
    theta3: Theta3, // Pergelangan Kaki (Ankle)
  };
}

const L1 = 3;
const L2 = 3;
const L3 = 1;
const Xe = 5;
const Ze = 1;
const Phi = 0; // 0 radian (horizontal)

const result = inverseKinematics3DOF(Xe, Ze, L1, L2, L3, Phi);

if (result) {
  // Konversi ke derajat untuk dibaca
  const radToDeg = (rad) => rad * (180 / Math.PI);

  console.log("\n--- Hasil (Dalam Radian) ---");
  console.log(`Theta 1 (Pinggul): ${result.theta1}`);
  console.log(`Theta 2 (Lutut): ${result.theta2}`);
  console.log(`Theta 3 (Ankle): ${result.theta3}`);

  console.log("\n--- Hasil (Dalam Derajat) ---");
  console.log(`Theta 1 (Pinggul): ${radToDeg(result.theta1).toFixed(2)} deg`);
  console.log(`Theta 2 (Lutut): ${radToDeg(result.theta2).toFixed(2)} deg`);
  console.log(`Theta 3 (Ankle): ${radToDeg(result.theta3).toFixed(2)} deg`);
}
