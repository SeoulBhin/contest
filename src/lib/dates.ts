export function getDDay(deadline: string): number {
  // 시각이 아니라 한국 날짜끼리 뺀다(마감 당일이 0)
  const today = new Date().toLocaleDateString("sv-SE", { timeZone: "Asia/Seoul" });
  return Math.round((Date.parse(deadline) - Date.parse(today)) / 86_400_000);
}

export function formatDate(dateStr: string): string {
  const date = new Date(dateStr);
  return date.toLocaleDateString("ko-KR", {
    year: "numeric",
    month: "long",
    day: "numeric",
  });
}

export function formatLastUpdated(isoStr: string): string {
  const date = new Date(isoStr);
  return date.toLocaleString("ko-KR", {
    year: "numeric",
    month: "long",
    day: "numeric",
    hour: "2-digit",
    minute: "2-digit",
    timeZone: "Asia/Seoul",
  });
}

export function isExpired(deadline: string): boolean {
  return getDDay(deadline) < 0;
}
