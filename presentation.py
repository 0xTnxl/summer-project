# Creating an improved, more legible bidirectional architecture diagram
# Enhanced spacing, colors, and text formatting for better visibility

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch, FancyArrowPatch
import matplotlib.patches as mpatches

# Create larger figure with more space
fig, ax = plt.subplots(figsize=(20, 14))
ax.set_xlim(0, 20)
ax.set_ylim(0, 14)
ax.axis('off')

# Define color scheme for better visibility
colors = {
    'user': '#E3F2FD',           # Light blue
    'gateway': '#FFF3E0',        # Light orange  
    'internal': '#E8F5E8',       # Light green
    'exchange': '#F3E5F5',       # Light purple
    'float': '#FFF9C4',          # Light yellow
    'rails': '#FFEBEE',          # Light red/pink
    'optimization': '#F0F4C3'    # Light lime
}

# Helper to draw enhanced labeled boxes
def enhanced_box(x, y, w, h, text, fontsize=10, color='white', border_color='black', border_width=2):
    # Create rounded rectangle with color
    rect = FancyBboxPatch((x, y), w, h, 
                         boxstyle="round,pad=0.05", 
                         facecolor=color, 
                         edgecolor=border_color,
                         linewidth=border_width)
    ax.add_patch(rect)
    
    # Add text with better formatting
    ax.text(x + w/2, y + h/2, text, 
            ha='center', va='center', 
            fontsize=fontsize, 
            weight='bold' if fontsize > 10 else 'normal',
            wrap=True)

# Title
ax.text(10, 13.2, "Cross-Border Payment Architecture", 
        fontsize=18, ha='center', weight='bold')

# Section headers
ax.text(1, 12.0, "NGN → USD/GBP FLOW", fontsize=14, weight='bold', color='blue')
ax.text(1, 4.5, "USD/GBP → NGN FLOW", fontsize=14, weight='bold', color='red')

# Top flow: NGN -> USD/GBP (with more spacing)
enhanced_box(0.5, 10.5, 4, 1.8, "USER\n(NGN Sender)\n\nMobile / Web App\nSelect: Deposit/Withdraw", 
             fontsize=11, color=colors['user'])

enhanced_box(5.5, 10.5, 4, 1.8, "PAYMENT GATEWAY\n\nFlutterwave / Paystack\nCollect NGN (instant)\nWebhook: payment.succeeded", 
             fontsize=11, color=colors['gateway'])

enhanced_box(10.5, 10.5, 4.5, 1.8, "INTERNAL LEDGER\n& ORCHESTRATOR\n\nLock Rate, Reserve USDC\nKYC/AML (parallel checks)", 
             fontsize=11, color=colors['internal'])

enhanced_box(16, 10.5, 3.5, 1.8, "BYBIT EXCHANGE\n\nOne-Click Buy\n(NGN → USDC)\nConvert API\n(USDC → USD/GBP)", 
             fontsize=11, color=colors['exchange'])

# Float pools (middle section with better spacing)
enhanced_box(2, 7.5, 4.5, 1.8, "FLUTTERWAVE\nNGN FLOAT\n\n(Prefunded NGN Pool)\nUsed for instant\nNGN payouts", 
             fontsize=11, color=colors['float'])

enhanced_box(7.5, 7.5, 4.5, 1.8, "BYBIT\nCRYPTO FLOAT\n\n(USDC/USDT Pool)\nUsed for instant\ncrypto swaps", 
             fontsize=11, color=colors['float'])

enhanced_box(13, 7.5, 4.5, 1.8, "STRIPE\nFIAT FLOAT\n\n(USD/GBP Balance)\nUsed for instant payouts\nvia method='instant'", 
             fontsize=11, color=colors['float'])

# Bottom flow: USD/GBP -> NGN (with more spacing)
enhanced_box(0.5, 2.2, 4, 1.8, "USER\n(USD/GBP Sender)\n\nSends to Stripe balance\n(Deposit: Card/Wire)", 
             fontsize=11, color=colors['user'])

enhanced_box(5.5, 2.2, 4, 1.8, "INTERNAL LEDGER\n& ORCHESTRATOR\n\nLock Rate, Reserve USDC\nKYC/AML (parallel checks)", 
             fontsize=11, color=colors['internal'])

enhanced_box(10.5, 2.2, 4.5, 1.8, "BYBIT EXCHANGE\n\nConvert USD/GBP → USDC\nOne-Click Sell / P2P\nto NGN equivalent", 
             fontsize=11, color=colors['exchange'])

enhanced_box(16, 2.2, 3.5, 1.8, "FLUTTERWAVE\nPAYSTACK\n\nSend NGN to Recipient\n(Instant NGN rails)", 
             fontsize=11, color=colors['gateway'])

# Bank rails section (bottom left)
enhanced_box(0.5, 0.2, 6, 1.6, "BANK RAILS & PAYMENT METHODS\n\n• US: RTP / FedNow / ACH\n• UK: FPS / CHAPS\n• Push-to-card: Visa Direct / Mastercard Send\n• RTP/FedNow/Push-to-card = Instant Settlement", 
             fontsize=10, color=colors['rails'])

# Optimizations section (bottom right)
enhanced_box(13.5, 0.2, 6, 1.6, "OPTIMIZATIONS & OPERATIONS\n\n• Prefund sizing: baseline $2k, buffer $3k\n• Real-time top-up (RTP to Stripe)\n• Sponsor bank / direct FedNow/RTP integration\n• Use Wise/Airwallex for route optimization\n• Fallback: P2P or delayed ACH\n• Monitoring: webhooks, retry & reconcile", 
             fontsize=10, color=colors['optimization'])

# Direct wallet section (center)
enhanced_box(7, 5.5, 8, 1.5, "DIRECT WALLET MODE (USDC)\n\n• Deposit: Receive USDC directly to user's external wallet\n  Flow: Flutterwave/Bybit convert → send USDC to user's wallet\n• Withdraw: User sends USDC from wallet → Bybit swap → NGN/GBP/USD payout", 
             fontsize=10, color='#F5F5F5')

# Enhanced arrow function with better styling
def enhanced_arrow(start, end, label=None, label_pos=0.5, color='darkblue', style='->', width=2):
    arrow = FancyArrowPatch(start, end, 
                           arrowstyle=style, 
                           mutation_scale=25, 
                           linewidth=width,
                           color=color)
    ax.add_patch(arrow)
    
    if label:
        # Calculate label position with offset
        x = start[0] + (end[0] - start[0]) * label_pos
        y = start[1] + (end[1] - start[1]) * label_pos + 0.4
        
        # Add label with background for better readability
        bbox_props = dict(boxstyle="round,pad=0.3", facecolor='white', edgecolor='gray', alpha=0.8)
        ax.text(x, y, label, fontsize=9, ha='center', va='center', 
                bbox=bbox_props, weight='bold')

# Top flow arrows (NGN → USD/GBP)
enhanced_arrow((4.5, 11.4), (5.5, 11.4), 
               "NGN Instant Collect\nWebhook Triggers\nOrchestration", 0.5, 'blue')

enhanced_arrow((9.5, 11.4), (10.5, 11.4), 
               "Reserve USDC\nOne-Click Buy\nor P2P", 0.5, 'blue')

enhanced_arrow((15, 11.4), (16, 11.4), 
               "Convert USDC→USD/GBP\nBybit Convert API", 0.5, 'blue')

enhanced_arrow((17.7, 10.5), (15.5, 9.3), 
               "Trigger Payout\nStripe API\nmethod='instant'", 0.3, 'blue')

# Float usage arrows
enhanced_arrow((12, 9.3), (14, 8.8), 
               "Debit Stripe Float\nEnsure prefund > payout", 0.5, 'orange')

# Bottom flow arrows (USD/GBP → NGN)
enhanced_arrow((4.5, 3.1), (5.5, 3.1), 
               "Stripe Deposit\nNotification\nInternal Ledger Credits", 0.5, 'red')

enhanced_arrow((9.5, 3.1), (10.5, 3.1), 
               "Convert USD/GBP → USDC\nBybit Convert API", 0.5, 'red')

enhanced_arrow((15, 3.1), (16, 3.1), 
               "Sell USDC → NGN\nOne-Click Sell / P2P", 0.5, 'red')

enhanced_arrow((16, 4.0), (17.7, 4.0), 
               "Flutterwave sends NGN\nInstant NGN Rails", 0.5, 'red')

# Float replenishment arrows (curved for better visibility)
enhanced_arrow((4.2, 10.5), (4.2, 9.3), 
               "NGN Inflows\nTop-up Float", 0.5, 'green', width=2)

enhanced_arrow((15.2, 9.3), (15.2, 9.3), 
               "USD/GBP Deposits\nTop-up Float", 0.5, 'green', width=2)

enhanced_arrow((9.7, 4.0), (9.7, 7.5), 
               "Replenish Crypto Float\nMarket Buys / P2P", 0.5, 'green', width=2)

# SLA and performance notes (enhanced)
ax.text(10, 13.7, "Target SLA: ≤ 4 minutes end-to-end (typical 90s–4min)", 
        fontsize=14, ha='center', weight='bold', 
        bbox=dict(boxstyle="round,pad=0.5", facecolor='lightblue', alpha=0.7))

ax.text(10, 13.0, "Key Success Factors: Prefunded floats, KYC automation, instant payment rails", 
        fontsize=12, ha='center', style='italic')

# Add legend for color coding
legend_elements = [
    mpatches.Patch(color=colors['user'], label='User Interface'),
    mpatches.Patch(color=colors['gateway'], label='Payment Gateways'),
    mpatches.Patch(color=colors['internal'], label='Internal Systems'),
    mpatches.Patch(color=colors['exchange'], label='Exchange/Trading'),
    mpatches.Patch(color=colors['float'], label='Float/Liquidity Pools'),
    mpatches.Patch(color=colors['rails'], label='Banking Rails'),
    mpatches.Patch(color=colors['optimization'], label='Operations & Optimization')
]

ax.legend(handles=legend_elements, loc='upper left', bbox_to_anchor=(0.02, 0.98), fontsize=10)

plt.tight_layout()
plt.savefig('./improved_crossborder_flow.png', dpi=200, bbox_inches='tight', 
            facecolor='white', edgecolor='none')
plt.show()

print("Enhanced diagram saved to /mnt/data/improved_crossborder_flow.png")
print("\nKey improvements:")
print("• Larger figure size (20x14) with better spacing")
print("• Color-coded components for easy identification") 
print("• Enhanced boxes with rounded corners and better typography")
print("• Improved arrows with background labels for readability")
print("• Added legend for color coding")
print("• Better visual hierarchy with section headers")
print("• Higher resolution output (200 DPI)")