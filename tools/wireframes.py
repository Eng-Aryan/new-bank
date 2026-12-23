"""Builds the annotated wireframes (SVG + PNG). Run from the repository root: python3 tools/wireframes.py"""
import cairosvg
from xml.sax.saxutils import escape
def T(x,y,s,size=14,w='normal',c='#111827'): return f'<text x="{x}" y="{y}" font-family="Helvetica" font-size="{size}" font-weight="{w}" fill="{c}">{escape(s)}</text>'
def box(x,y,w,h,f='#fff',s='#9ca3af',sw=1): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
def field(x,y,w,label,val=''): return T(x,y,label,12,c='#374151')+box(x,y+6,w,36)+T(x+10,y+29,val,13,c='#6b7280')
def btn(x,y,w,label,kind='p'):
    f,s,c={'p':('#4f46e5','#4f46e5','#fff'),'g':('#fff','#4f46e5','#4f46e5'),'d':('#be123c','#be123c','#fff')}[kind]
    return box(x,y,w,38,f,s)+T(x+14,y+24,label,13,'bold',c)
def pin(n,x,y): return f'<circle cx="{x}" cy="{y}" r="11" fill="#f59e0b"/>'+T(x-4,y+5,str(n),13,'bold')
def banner(x,y,w,msg): return box(x,y,w,40,'#ffe4e6','#be123c',2)+T(x+12,y+25,'! '+msg,13,c='#881337')
def page(name,title,body,notes):
    out=T(24,34,title,20,'bold')+box(24,52,600,520,'#f9fafb')+body
    out+=T(652,72,'Annotations (accessibility: WCAG 2.1)',15,'bold'); y=102
    for n,lines in enumerate(notes,1):
        out+=pin(n,663,y-5)
        for l in lines: out+=T(684,y,l,13); y+=19
        y+=16
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="596"><rect width="1100" height="596" fill="#fff"/>{out}</svg>'
    open(f'docs/ui-ux/{name}.svg','w').write(svg); cairosvg.svg2png(bytestring=svg.encode(),write_to=f'docs/ui-ux/{name}.png',output_width=1650)
def nav(active): return box(36,64,110,496,'#eef2ff')+''.join(T(50,96+i*34,n,13,'bold' if n==active else 'normal') for i,n in enumerate(['Overview','Send','History','Payees','Cards','Goals','Security']))
page('wireframe-1-signin','Sign in (error banner)',box(160,90,360,450)+T(184,128,'Welcome back',18,'bold')+field(184,160,310,'Email','you@example.com')+field(184,224,310,'Password','••••••••••')+field(184,288,310,'Authenticator code','6 digits')+banner(184,352,310,'Incorrect email or password')+btn(184,408,310,'Sign in')+T(184,478,'Forgot password?',13,c='#4f46e5')+T(184,506,'New here? Open an account',13,c='#4f46e5')+pin(1,510,181)+pin(2,510,372)+pin(3,510,427),
 [['Every field has a visible label and an','autocomplete hint (1.3.1, 1.3.5, 3.3.2).'],['Error uses role="alert", has text, and does','not rely on colour alone (1.4.1, 4.1.3).','Sign-in gives the same message for unknown','e-mail and wrong password.'],['Button is disabled and reads "Please wait…"','while sending, to stop double submits.']])
page('wireframe-2-overview','Overview (page error banner)',nav('Overview')+banner(160,70,450,'Cannot reach the bank. Check your connection.')+btn(510,71,96,'Try again','g')+box(160,126,220,120,'#312e81')+T(176,154,'Available balance',12,c='#fff')+T(176,192,'$1,250.00',24,'bold','#fff')+T(176,226,'•••• •••• •• 42',13,c='#fff')+box(396,126,214,120)+T(408,150,'Money in vs out',13,'bold')+field(408,162,190,'Amount (USD)')+btn(408,208,90,'Deposit')+btn(506,208,92,'Withdraw','g')+box(160,262,450,130)+T(176,288,'Cash flow: 6 months (chart)',13)+box(160,408,450,152)+T(176,434,'Recent activity',13,'bold')+T(176,466,'↓ Deposit        +$500.00',13)+T(176,494,'↑ Withdrawal     −$50.00',13)+pin(1,620,70)+pin(2,372,134)+pin(3,620,226)+pin(4,40,66),
 [['Page banner stays until fixed (toasts fade).','role="alert" with a "Try again" button (3.3.3).'],['Show/copy number buttons have aria-labels;','number is masked by default.'],['Withdraw opens a confirmation modal (3.3.4).'],['"Skip to content" link appears on Tab (2.4.1).','Current page is marked aria-current="page".','Every control has a visible focus ring (2.4.7).']])
page('wireframe-3-modals','Confirmation modals',box(36,64,576,496,'#6b7280')+box(120,96,400,180)+T(144,130,'Confirm withdrawal',18,'bold')+T(144,162,'Withdraw $50.00 from your account?')+btn(292,212,90,'Cancel','g')+btn(394,212,102,'Withdraw')+box(120,300,400,180)+T(144,334,'Close this card?',18,'bold')+T(144,366,'Card ending 4821 will stop working.')+T(144,386,'This cannot be undone.')+btn(280,420,90,'Cancel','g')+btn(382,420,116,'Close card','d')+pin(1,520,96)+pin(2,292,212)+pin(3,500,420),
 [['Native <dialog> + showModal(): focus stays','inside, background is inert (2.1.2, 2.4.3).','aria-labelledby and aria-describedby set.'],['Cancel has focus first. Esc also cancels.','Focus returns to the button that opened it.'],['Danger actions: red AND a clear verb on the','button, never just "OK" (1.4.1, 3.3.4).','Used for: withdraw, close card, delete goal,','remove payee, freeze account, Face ID off.']])
page('wireframe-4-send','Send money: review step',nav('Send')+T(170,96,'1 Details  >  2 REVIEW  >  3 Done',13,'bold','#4f46e5')+box(160,112,450,330)+T(180,142,'You are sending',13,c='#6b7280')+T(180,184,'$150.00',34,'bold')+T(180,226,'To account')+T(480,226,'1234567890',14,'bold')+T(180,256,'Note')+T(480,256,'rent')+T(180,286,'Fee')+T(480,286,'$0.00')+box(180,306,410,40,'#fef3c7','#b45309')+T(192,331,'Check the account number. Transfers can’t be undone.',13)+btn(180,370,90,'Edit','g')+btn(282,370,150,'Confirm & send')+pin(1,400,96)+pin(2,596,306)+pin(3,446,388),
 [['Step list shows progress in text,','not only with colour.'],['Review before an irreversible money transfer','(3.3.4 Error prevention, financial).'],['Button shows "Sending…" and is disabled,','so one click sends one transfer.'],['Text contrast is at least 4.5:1 (1.4.3).','Animations stop with reduced motion (2.3.3).']])
