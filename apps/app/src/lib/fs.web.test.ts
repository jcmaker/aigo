// 웹용 expo-file-system 대역(fs.web.ts)이 현장 모드 저장 방식(scene-store)대로 동작하는지 본다.
const store = new Map<string, string>();
// Object.keys(localStorage)가 저장된 키를 돌려주도록 Map을 펼친 객체로 흉내 낸다.
Object.defineProperty(globalThis, 'localStorage', {
  value: new Proxy({} as Record<string, unknown>, {
    get: (_t, k: string) =>
      ({ getItem: (x: string) => store.get(x) ?? null, setItem: (x: string, v: string) => void store.set(x, v), removeItem: (x: string) => void store.delete(x) })[k as 'getItem'],
    ownKeys: () => [...store.keys()],
    getOwnPropertyDescriptor: () => ({ enumerable: true, configurable: true }),
  }),
});

import { Directory, File, Paths } from './fs.web';

test('글은 저장·읽기·삭제되고, 복사한 사진은 원본 URI로 목록에 나온다', () => {
  const dir = new Directory(Paths.document, 'scene');
  expect(dir.exists).toBe(false);

  new File(dir, 'insurer.txt').write('1588-0000');
  expect(new File(dir, 'insurer.txt').textSync()).toBe('1588-0000');

  new File('blob:http://x/abc').copy(new File(dir, '1-a.jpg'));
  expect(dir.list().map((f) => f.name).sort()).toEqual(['1-a.jpg', 'insurer.txt']);
  expect(new File(dir, '1-a.jpg').uri).toBe('blob:http://x/abc');

  new File(dir, '1-a.jpg').delete();
  expect(new File(dir, '1-a.jpg').exists).toBe(false);
  expect(() => new File(dir, 'none.json').textSync()).toThrow();
});
