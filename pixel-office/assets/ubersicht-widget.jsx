// 小办公室：桌面小组件（Übersicht）
// 调大小：改 SCALE；调位置：改 className 里的 top / right
const SCALE = 0.5;
const W = 1280, H = 1130;

export const refreshFrequency = 10 * 60 * 1000; // 每 10 分钟刷新一次

export const initialState = { hidden: false };
export const updateState = (event, prev) =>
  event.type === 'TOGGLE' ? { ...prev, hidden: !prev.hidden } : prev;

export const className = `
  top: 24px;
  right: 24px;
`;

const btn = {
  position: 'absolute', top: 8, right: 8, zIndex: 2,
  border: '2px solid #2a2118', background: '#f2b632', color: '#2a2118',
  borderRadius: 999, padding: '4px 12px', font: '600 13px -apple-system, sans-serif',
  cursor: 'pointer', boxShadow: '0 3px 0 #2a2118',
};

export const render = ({ hidden }, dispatch) => {
  const toggle = () => dispatch({ type: 'TOGGLE' });
  if (hidden) {
    return (
      <div onClick={toggle} title="展开小办公室" style={{
        ...btn, position: 'relative', top: 0, right: 0, padding: '8px 14px', fontSize: 14,
      }}>小办公室 ▾</div>
    );
  }
  return (
    <div style={{
      position: 'relative', width: Math.round(W * SCALE), height: Math.round(H * SCALE),
      borderRadius: 16, overflow: 'hidden', boxShadow: '0 12px 30px rgba(0,0,0,.35)', background: '#f4ecdc',
    }}>
      <div onClick={toggle} title="收起" style={btn}>收起 ▴</div>
      <iframe
        src={`pixel-office.widget/page.html?t=${Date.now()}`}
        style={{ width: W, height: H, border: 0, transform: `scale(${SCALE})`, transformOrigin: '0 0' }}
      />
    </div>
  );
};
