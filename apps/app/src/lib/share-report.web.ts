import type { Report } from './analysis';
import { reportHtml } from './report-html';

/**
 * 웹: 레포트를 새 창에 띄우고 인쇄 창을 연다. 사용자는 인쇄 창에서 "PDF로 저장"을 고른다 (ADR 0053).
 * 창은 누른 직후 바로 열어야 팝업 차단에 걸리지 않으므로 await 앞에서 연다.
 */
export async function shareReportPdf(report: Report, createdAt: string, _id: string | number): Promise<void> {
  const w = window.open('', '_blank');
  if (!w) throw new Error('팝업이 막혀 레포트를 열지 못했어요. 팝업을 허용해 주세요.');
  w.document.write(reportHtml(report, createdAt));
  w.document.close();
  w.onload = () => w.print();
  setTimeout(() => w.print(), 500);
}
