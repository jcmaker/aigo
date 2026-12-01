import type { TextStyle } from 'react-native';

export const color = {
  brand200: '#EAF0FB',
  brand400: '#9DB4E6',
  brand: '#3A64C4',
  brand600: '#2A4E9E',
  onBrand: '#FFFFFF', // brand 바탕 위 글자·아이콘
  online: '#30A46C', // 기기 연결됨 점
  mint: '#3FCF8E', // 로고 민트. 어두운 바탕 위 포인트로만 쓴다(흰 바탕 글씨 금지, ADR 0026)
  ink: '#1A2B4C',
  ink2: '#26395E',
  ink3: '#344A73',
  sceneCard: '#1A2B4C', // 사고 현장 질문 카드: 앱의 남색(ink)과 같다(ADR 0035)
  // 새 로고 색(디자인 시스템 v1.0). 지금은 로고·아이콘·시작 화면에만 쓴다. 화면 전체 교체는 따로 한다.
  navy: '#25437C', // 로고 바탕 가운데
  navyDeep: '#162A58',
  navyNight: '#0E1C40', // 로고 바탕 가장자리, 스플래시
  signal: '#F04438', // 로고 포착점. 점·면·큰 아이콘 전용(흰 바탕 글씨 금지)
  white: '#FFFFFF',
  bg: '#F3F5F8', // 화면 바탕: 남색 기운의 밝은 회색(ADR 0028). 흰 카드는 line 테두리로 구분한다
  line: '#E6E9EF', // 바탕 위 흰 카드·버튼 테두리
  gray2: '#F9F9F9',
  gray3: '#F0F0F0',
  gray4: '#E8E8E8',
  gray9: '#8D8D8D',
  gray11: '#646464',
  gray12: '#202020',
  warning300: '#FFF4D5',
  warning600: '#DC7B18',
  danger300: '#FFF0EE',
  danger: '#E54D2E',
  danger600: '#CA3214',
  sceneIcon: '#FF7A5C',
  // 리포트 화면(ADR 0027): 흰 바탕에서는 진한 민트 글씨와 연한 민트 바탕을 쓴다(대비 4.5:1 이상).
  mintDeep: '#0B7A4D',
  mintSoft: '#E3F8EE',
  tabInactive: '#64748B', // 리포트 탭 비선택 글씨(흰 바탕 대비 4.76:1)
  tabLine: '#E2E8F0', // 리포트 탭 아래 구분선
} as const;

export const space = { 1: 4, 2: 8, 3: 12, 4: 16, 5: 20, 6: 24, 8: 32 } as const;

export const radius = { card: 24, video: 20, row: 16, input: 14, icon: 12, pill: 999 } as const;

const tabular: TextStyle['fontVariant'] = ['tabular-nums'];

export const type = {
  display: { fontSize: 34, fontWeight: '800', letterSpacing: -1, fontVariant: tabular },
  title: { fontSize: 24, fontWeight: '800', letterSpacing: -0.5, fontVariant: tabular },
  headline: { fontSize: 17, fontWeight: '700', fontVariant: tabular },
  body: { fontSize: 15, fontWeight: '400', fontVariant: tabular },
  label: { fontSize: 13, fontWeight: '600', fontVariant: tabular },
  caption: { fontSize: 13, fontWeight: '400', fontVariant: tabular },
  micro: { fontSize: 11.5, fontWeight: '500', fontVariant: tabular },
} satisfies Record<string, TextStyle>;

// 떠 있는 하단 메뉴가 차지하는 높이: 메뉴 46 + 위 14 + 아래 여백 18. 기기 안전 영역(insets.bottom)은 Screen이 따로 더한다.
export const tabBarSpace = 46 + 14 + 18;
