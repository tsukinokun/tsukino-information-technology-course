// サーバールームらしさを出す小さな紋章（サーバーラック）。装飾なので読み上げない。
export function RackEmblem({ size = 34 }: { size?: number }) {
  return (
    <svg className="emblem" width={size} height={size} viewBox="0 0 32 32" aria-hidden="true" shapeRendering="crispEdges">
      <rect x="6" y="3" width="20" height="26" fill="none" stroke="currentColor" strokeWidth="1.5" />
      <rect x="9" y="6" width="14" height="5" fill="none" stroke="currentColor" strokeWidth="1.2" />
      <rect x="9" y="13.5" width="14" height="5" fill="none" stroke="currentColor" strokeWidth="1.2" />
      <rect x="9" y="21" width="14" height="5" fill="none" stroke="currentColor" strokeWidth="1.2" />
      <rect x="11" y="8" width="2" height="1.5" className="emblem-led" fill="currentColor" />
      <rect x="11" y="15.5" width="2" height="1.5" className="emblem-led" fill="currentColor" />
      <rect x="11" y="23" width="2" height="1.5" className="emblem-led" fill="currentColor" />
      <rect x="15" y="8" width="6" height="1" fill="currentColor" />
      <rect x="15" y="15.5" width="6" height="1" fill="currentColor" />
      <rect x="15" y="23" width="6" height="1" fill="currentColor" />
    </svg>
  );
}
