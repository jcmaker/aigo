/**
 * 웹용 expo-file-system 대역 (ADR 0053). 앱 코드가 쓰는 만큼만 있다.
 * - 글(JSON·전화번호 등)은 localStorage에 둔다.
 * - 사진처럼 복사한 파일은 원본 blob URI를 기억해 두기만 한다. 페이지를 새로 열면 사라진다.
 *   ponytail: 사진을 오래 보관해야 하면 IndexedDB에 Blob으로 저장한다.
 */
const PREFIX = 'aigo-fs:';
const copies = new Map<string, string>(); // 경로 -> 원본 blob/data URI

const has = (path: string) => copies.has(path) || localStorage.getItem(PREFIX + path) !== null;
const allPaths = () => [
  ...copies.keys(),
  ...Object.keys(localStorage).filter((k) => k.startsWith(PREFIX)).map((k) => k.slice(PREFIX.length)),
];

export enum UploadType {
  BINARY_CONTENT = 0,
}

export class Directory {
  readonly path: string;
  constructor(parent: Directory | string, name?: string) {
    this.path = typeof parent === 'string' ? parent : `${parent.path}/${name}`;
  }
  get uri() {
    return `web-fs://${this.path}/`;
  }
  get exists() {
    return allPaths().some((p) => p.startsWith(this.path + '/'));
  }
  create(_options?: unknown) {}
  list(): File[] {
    const names = new Set(
      allPaths()
        .filter((p) => p.startsWith(this.path + '/'))
        .map((p) => p.slice(this.path.length + 1))
        .filter((rest) => !rest.includes('/')),
    );
    return [...names].map((n) => new File(this, n));
  }
}

export class File {
  readonly path: string;
  constructor(parent: Directory | string, name?: string) {
    if (parent instanceof Directory) this.path = `${parent.path}/${name}`;
    else this.path = parent.startsWith('web-fs://') ? parent.slice('web-fs://'.length) : parent;
  }
  /** 복사해 둔 파일은 화면에 바로 띄울 수 있게 원본 URI를 준다. */
  get uri() {
    return copies.get(this.path) ?? (this.path.includes(':') ? this.path : `web-fs://${this.path}`);
  }
  get name() {
    return this.path.split('/').pop() ?? '';
  }
  get exists() {
    return has(this.path);
  }
  get size() {
    return 0; // 웹 선택기가 크기를 따로 준다.
  }
  textSync(): string {
    const v = localStorage.getItem(PREFIX + this.path);
    if (v === null) throw new Error(`없는 파일: ${this.path}`);
    return v;
  }
  write(text: string) {
    localStorage.setItem(PREFIX + this.path, text);
  }
  delete() {
    copies.delete(this.path);
    localStorage.removeItem(PREFIX + this.path);
  }
  copy(dest: File) {
    copies.set(dest.path, this.uri);
  }
  async move(dest: File, _options?: unknown) {
    this.copy(dest);
    this.delete();
  }
  /** 서명 URL로 PUT 한다. 진행률은 XHR로만 받을 수 있다. */
  createUploadTask(
    url: string,
    o: { httpMethod: string; headers?: Record<string, string>; signal?: AbortSignal; onProgress?: (p: { bytesSent: number; totalBytes: number }) => void },
  ) {
    const src = this.uri;
    return {
      uploadAsync: async (): Promise<{ status: number }> => {
        const blob = await (await fetch(src)).blob();
        return new Promise((resolve, reject) => {
          const xhr = new XMLHttpRequest();
          xhr.open(o.httpMethod, url);
          for (const [k, v] of Object.entries(o.headers ?? {})) xhr.setRequestHeader(k, v);
          xhr.upload.onprogress = (e) => o.onProgress?.({ bytesSent: e.loaded, totalBytes: e.total });
          xhr.onload = () => resolve({ status: xhr.status });
          xhr.onerror = () => reject(new Error('업로드 실패'));
          xhr.onabort = () => reject(new Error('업로드 취소'));
          o.signal?.addEventListener('abort', () => xhr.abort());
          xhr.send(blob);
        });
      },
    };
  }
}

export const Paths = {
  document: new Directory('document'),
  cache: new Directory('cache'),
};
