import { Image } from 'react-native';

// 가로 로고(756x237, 남색 글자 + 빨간 점). 밝은 바탕용.
export function Wordmark({ height = 34 }: { height?: number }) {
  return (
    <Image
      accessibilityLabel="AIGO"
      source={require('../../assets/brand/logo-navy.png')}
      style={{ height, width: (height * 756) / 237, alignSelf: 'flex-start' }}
      resizeMode="contain"
    />
  );
}
