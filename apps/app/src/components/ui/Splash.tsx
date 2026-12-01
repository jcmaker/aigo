import { useEffect, useRef } from 'react';
import { Animated, Easing, StyleSheet, View } from 'react-native';
import { color } from '@/theme';

// 글자 레이어 PNG(756x237)는 같은 캔버스라 겹치면 AIGO가 된다(scripts/brand.py).
// 빨간 점은 제자리에서 커져야 해서 PNG 대신 원으로 그린다. 캔버스 기준 중심 (633.4, 117.0), 지름 64.4.
const CANVAS_W = 756;
const CANVAS_H = 237;
const W = 240;
const k = W / CANVAS_W;
const H = CANVAS_H * k;
const DOT = 64.4 * k;
const DOT_X = 633.4 * k - DOT / 2;
const DOT_Y = 117.0 * k - DOT / 2;
const MOTION = 1400;
// 모션이 끝난 뒤 완성된 로고를 0.8초 더 보여 준다(ADR 0026).
const HOLD = 800;
const TOTAL = MOTION + HOLD;

const letters = [
  require('../../../assets/brand/splash-a.png'),
  require('../../../assets/brand/splash-i.png'),
  require('../../../assets/brand/splash-g.png'),
  require('../../../assets/brand/splash-o.png'),
];

const run = (v: Animated.Value, duration: number, delay: number, easing: (t: number) => number) =>
  Animated.timing(v, { toValue: 1, duration, delay, easing, useNativeDriver: true });

// 진입 모션 "포착": A·I·G·O가 0.09초 간격으로 떠오르고(0~0.72s), O 안에 빨간 점이 톡 찍힌 뒤(0.75~1.13s)
// 점에서 빨간 고리가 O 안쪽 가장자리까지 한 번 퍼진다(1.0~1.4s). 그 뒤 0.8초 멈춰 보여 주고 2.2s에 onDone.
// still이면 모션 없이 마지막 장면만 그린다(이미 한 번 재생한 뒤 index가 다시 마운트될 때).
export function Splash({ onDone, still = false }: { onDone?: () => void; still?: boolean }) {
  const from = still ? 1 : 0;
  const glyphs = useRef(letters.map(() => new Animated.Value(from))).current;
  const dot = useRef(new Animated.Value(from)).current;
  const pulse = useRef(new Animated.Value(from)).current;

  // 부모가 매번 새 함수를 넘겨도 모션이 다시 시작되지 않도록 최신 콜백만 ref로 들고 있다.
  const cb = useRef(onDone);
  cb.current = onDone;

  useEffect(() => {
    if (still) return;
    // 완료 시점은 애니메이션 콜백이 아니라 타이머로 정한다(결정적이고 테스트하기 쉽다).
    const t = setTimeout(() => cb.current?.(), TOTAL);
    const anim = Animated.parallel([
      ...glyphs.map((v, i) => run(v, 450, i * 90, Easing.out(Easing.cubic))),
      run(dot, 380, 750, Easing.bezier(0.3, 1.6, 0.5, 1)),
      run(pulse, 400, 1000, Easing.out(Easing.quad)),
    ]);
    anim.start();
    return () => { clearTimeout(t); anim.stop(); };
  }, [glyphs, dot, pulse, still]);

  return (
    <View style={s.root} accessible accessibilityLabel="AIGO">
      {letters.map((src, i) => (
        <Animated.Image
          key={i}
          source={src}
          style={[s.layer, {
            opacity: glyphs[i],
            transform: [{ translateY: glyphs[i].interpolate({ inputRange: [0, 1], outputRange: [14, 0] }) }],
          }]}
        />
      ))}
      <Animated.View
        style={[s.dot, s.ring, {
          opacity: pulse.interpolate({ inputRange: [0, 0.01, 1], outputRange: [0, 0.7, 0] }),
          transform: [{ scale: pulse.interpolate({ inputRange: [0, 1], outputRange: [1, 1.75] }) }],
        }]}
      />
      <Animated.View style={[s.dot, { backgroundColor: color.signal, transform: [{ scale: dot }] }]} />
    </View>
  );
}

// 로고 한 묶음만 그린다. 화면 안의 세로 위치와 바탕은 index가 정한다.
const s = StyleSheet.create({
  root: { width: W, height: H },
  layer: { position: 'absolute', left: 0, top: 0, width: W, height: H },
  dot: { position: 'absolute', left: DOT_X, top: DOT_Y, width: DOT, height: DOT, borderRadius: DOT / 2 },
  ring: { borderWidth: 2, borderColor: color.signal },
});
