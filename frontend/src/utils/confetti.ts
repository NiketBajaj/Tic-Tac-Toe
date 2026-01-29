/**
 * Confetti celebration utility.
 */

import confetti from 'canvas-confetti';

let currentAudio: HTMLAudioElement | null = null;

export const triggerWinCelebration = (): void => {
  const duration = 3 * 1000;
  const animationEnd = Date.now() + duration;
  const defaults = { startVelocity: 30, spread: 360, ticks: 60, zIndex: 0 };

  const randomInRange = (min: number, max: number): number => {
    return Math.random() * (max - min) + min;
  };

  // Play sound and store reference
  const audio = new Audio(
    'https://actions.google.com/sounds/v1/crowds/battle_crowd_celebrate_stutter.ogg'
  );
  currentAudio = audio;
  audio.play().catch((error) => {
    console.log('Audio play failed:', error);
  });

  const interval = setInterval(() => {
    const timeLeft = animationEnd - Date.now();

    if (timeLeft <= 0) {
      clearInterval(interval);
      // Stop the audio when confetti ends
      if (currentAudio) {
        currentAudio.pause();
        currentAudio.currentTime = 0;
        currentAudio = null;
      }
      return;
    }

    const particleCount = 50 * (timeLeft / duration);

    // Left side confetti
    confetti({
      ...defaults,
      particleCount,
      origin: { x: randomInRange(0.1, 0.3), y: Math.random() - 0.2 },
    });

    // Right side confetti
    confetti({
      ...defaults,
      particleCount,
      origin: { x: randomInRange(0.7, 0.9), y: Math.random() - 0.2 },
    });
  }, 250);
};

export const playWinSound = (): void => {
  // This function is no longer needed as sound is integrated into triggerWinCelebration
  // Keeping it for backwards compatibility
};
