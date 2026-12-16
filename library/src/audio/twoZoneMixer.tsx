import React from 'react';
import { Audio, Sequence, interpolate, staticFile } from 'remotion';
import type { TimelineData } from '../core/types';
import { evaluateDuckingVolume } from './ducking';
import { SfxTrack } from './sfxMapper';

export interface AudioMixerProps {
  timeline: TimelineData;
  twoZoneLongForm?: boolean;
  introEndSec?: number;
}

/**
 * Unified Shorts & Two-Zone Long-Form Audio Mixer.
 * - Shorts mode: calm constant-floor ducked BGM (Gate V01) + lead voice + mapped SFX.
 * - Long-form Two-Zone mode: Zone 1 energetic intro bed -> smooth -33 dB drop to near-silent
 *   Zone 2 teaching bed, with SFX restricted to Zone 1.
 */
export const TwoZoneAudioMixer: React.FC<AudioMixerProps> = ({
  timeline,
  twoZoneLongForm = false,
  introEndSec = 35,
}) => {
  const { meta, shots } = timeline;
  const voiceSrc = meta.media.voice ? staticFile(meta.media.voice) : null;
  const bgmSrc = meta.media.bgm && (meta.volumes.bgm ?? 0) > 0 ? staticFile(meta.media.bgm) : null;
  const bgmStartFrame = Math.max(0, meta.bgmStartFrame || 0);
  const voiceStartFrame = Math.max(0, meta.voiceStartFrame || 0);

  const speechWindows = shots
    .filter((s) => s.wordCount > 0)
    .map((s) => ({ startFrame: s.startFrame, endFrame: s.endFrame }));

  const introEndFrame = Math.round(introEndSec * meta.fps);

  return (
    <>
      {voiceSrc && (
        <Sequence from={voiceStartFrame} durationInFrames={Math.max(1, meta.totalFrames - voiceStartFrame)}>
          <Audio src={voiceSrc} volume={meta.volumes.voice} />
        </Sequence>
      )}

      {bgmSrc && (
        <Sequence from={bgmStartFrame} durationInFrames={Math.max(1, meta.totalFrames - bgmStartFrame)}>
          <Audio
            src={bgmSrc}
            loop
            volume={(f) => {
              const absFrame = f + bgmStartFrame;
              if (twoZoneLongForm) {
                const zone1Vol = Math.min(0.28, meta.volumes.bgm);
                const zone2Vol = zone1Vol * 0.08; // ~ -22 to -33 dB drop for calm teaching
                const ramp = interpolate(
                  absFrame,
                  [Math.max(0, introEndFrame - meta.fps), introEndFrame + meta.fps],
                  [zone1Vol, zone2Vol],
                  { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' },
                );
                return evaluateDuckingVolume(absFrame, {
                  baseVolume: ramp,
                  duckedRatio: 1.0,
                  totalFrames: meta.totalFrames,
                  fps: meta.fps,
                });
              }
              return evaluateDuckingVolume(absFrame, {
                baseVolume: Math.min(0.26, meta.volumes.bgm),
                duckedRatio: 0.88,
                totalFrames: meta.totalFrames,
                fps: meta.fps,
                speechWindows,
              });
            }}
          />
        </Sequence>
      )}

      <SfxTrack
        timeline={timeline}
        maxFrame={twoZoneLongForm ? introEndFrame : meta.totalFrames}
      />
    </>
  );
};
