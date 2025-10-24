# Google Pay Integration Guide

## Overview
This e-commerce project now supports **Google Pay** as a payment method, allowing customers to make secure and fast payments using their Google account.

---

## Features Added

### 1. **Payment Method Selection**
- **Cash on Delivery (COD)**
- **Google Pay** ⭐ NEW
- **UPI / Online Payment**
- **Debit/Credit Card**

### 2. **Order Tracking**
- Transaction ID storage
- Payment status tracking (pending, completed, failed)
- Total amount recording

### 3. **Secure Payment Flow**
- Google Pay SDK integration
- Payment tokenization
- Transaction verification

---

## Configuration

### Step 1: Get Google Pay Merchant Credentials

1. **Register for Google Pay API**
   - Visit: [Google Pay Business Console](https://pay.google.com/business/console/)
   - Sign in with your Google account
   - Complete merchant registration

2. **Get Your Merchant ID**
   - Navigate to Settings → Integration
   - Copy your **Merchant ID**

3. **Choose Payment Gateway**
   - Select a supported payment gateway (e.g., Stripe, Braintree, Adyen)
   - Get your **Gateway Merchant ID**

### Step 2: Update Settings

Open `cart/settings.py` and update these values:

```python
# Google Pay Configuration
GOOGLE_PAY_MERCHANT_ID = 'your-actual-merchant-id'  # From Google Pay Console
GOOGLE_PAY_MERCHANT_NAME = 'Your Store Name'
GOOGLE_PAY_GATEWAY = 'stripe'  # Your payment gateway (stripe, braintree, etc.)
GOOGLE_PAY_GATEWAY_MERCHANT_ID = 'your-gateway-merchant-id'
GOOGLE_PAY_ENVIRONMENT = 'PRODUCTION'  # Change from TEST to PRODUCTION
```

### Step 3: Configure Environment Variables (Optional but Recommended)

Create a `.env` file in your project root:

```env
GOOGLE_PAY_MERCHANT_ID=BCR2DN4T5QWZZ3FH
GOOGLE_PAY_MERCHANT_NAME=Your E-Commerce Store
GOOGLE_PAY_GATEWAY_MERCHANT_ID=your_gateway_id
GOOGLE_PAY_ENVIRONMENT=TEST
```

---

## Testing Google Pay

### Test Mode (Current Configuration)
The project is currently configured for **TEST** mode:
- Uses Google Pay test environment
- No real transactions occur
- Perfect for development and testing

### Testing Steps

1. **Start the Development Server**
   ```bash
   python manage.py runserver
   ```

2. **Add Items to Cart**
   - Browse products
   - Add items to shopping cart

3. **Go to Checkout**
   - Navigate to checkout page
   - Fill in shipping information

4. **Select Google Pay**
   - Choose "Google Pay" as payment method
   - Google Pay button will appear

5. **Complete Payment**
   - Click the Google Pay button
   - Follow Google Pay payment flow
   - Order will be placed upon successful payment

### Expected Behavior

✅ **Google Pay Selected:**
- Google Pay button appears
- "Place Order" button hides
- Payment is processed through Google Pay

✅ **Other Payment Methods:**
- Standard "Place Order" button appears
- Google Pay button hidden

---

## Production Deployment

### Before Going Live:

1. **Update Environment to PRODUCTION**
   ```python
   GOOGLE_PAY_ENVIRONMENT = 'PRODUCTION'
   ```

2. **Configure Real Payment Gateway**
   - Replace `gateway: 'example'` with your actual gateway
   - Update gateway merchant ID
   - Configure gateway credentials

3. **Update Tokenization Settings**
   Edit `check.html` template:
   ```javascript
   const tokenizationSpecification = {
       type: 'PAYMENT_GATEWAY',
       parameters: {
           'gateway': 'stripe',  // Your actual gateway
           'gatewayMerchantId': 'your-real-gateway-id'
       }
   };
   ```

4. **Test Payment Flow**
   - Use real Google account
   - Test with small amount
   - Verify transaction recording

5. **Enable SSL/HTTPS**
   - Google Pay requires HTTPS in production
   - Configure SSL certificate
   - Update ALLOWED_HOSTS in settings.py

---

## Payment Gateways

Google Pay works with these popular gateways:

### Stripe
```javascript
{
    'gateway': 'stripe',
    'stripe:version': '2018-10-31',
    'stripe:publishableKey': 'pk_live_...'
}
```

### Braintree
```javascript
{
    'gateway': 'braintree',
    'braintree:apiVersion': 'v1',
    'braintree:sdkVersion': 'braintree.client.VERSION',
    'braintree:merchantId': 'your-merchant-id',
    'braintree:clientKey': 'your-client-key'
}
```

### Razorpay (Already Configured)
```javascript
{
    'gateway': 'razorpay',
    'razorpay:key': '{{ razorpay_key }}'
}
```

---

## Database Schema Updates

### Order Model Changes

New fields added to the `Order` model:

```python
class Order(models.Model):
    # ... existing fields ...
    
    # Google Pay specific fields
    transaction_id = models.CharField(max_length=200, null=True, blank=True)
    payment_status = models.CharField(max_length=20, default='pending')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
```

**Fields Explanation:**
- `transaction_id`: Unique payment transaction identifier
- `payment_status`: Current payment state (pending, completed, failed)
- `total_amount`: Total order amount in decimal format

---

## Admin Panel Features

### View Orders with Payment Info

In Django Admin (`/admin/`):
1. Navigate to **Shop → Orders**
2. See payment method for each order
3. View transaction ID for Google Pay payments
4. Check payment status

### Order Management

Admins can:
- Accept orders
- Reject orders
- View payment details
- Track payment status

---

## Security Considerations

### 1. **HTTPS Required**
- Google Pay requires HTTPS in production
- Use SSL certificate (Let's Encrypt, Cloudflare)

### 2. **Token Validation**
- Payment tokens should be validated server-side
- Implement gateway webhook verification

### 3. **Transaction Verification**
- Verify payment before order confirmation
- Log all transaction attempts
- Handle payment failures gracefully

### 4. **Environment Variables**
- Never commit real credentials to Git
- Use environment variables for sensitive data
- Keep `.env` file in `.gitignore`

---

## Troubleshooting

### Google Pay Button Not Appearing

**Possible Causes:**
1. JavaScript not loaded
2. Browser doesn't support Google Pay
3. Configuration errors

**Solution:**
```javascript
// Check browser console for errors
console.log('Google Pay loaded:', typeof google !== 'undefined');
```

### Payment Fails

**Check:**
1. Merchant ID is correct
2. Gateway configuration is valid
3. Network connectivity
4. Browser console for errors

### Transaction Not Recorded

**Verify:**
1. Form submission occurs after payment
2. Transaction ID is set correctly
3. Database migration completed
4. Check Django logs

---

## API Reference

### Google Pay Payment Data Request

```javascript
{
    apiVersion: 2,
    apiVersionMinor: 0,
    allowedPaymentMethods: [{
        type: 'CARD',
        parameters: {
            allowedAuthMethods: ['PAN_ONLY', 'CRYPTOGRAM_3DS'],
            allowedCardNetworks: ['MASTERCARD', 'VISA', 'AMEX']
        },
        tokenizationSpecification: {
            type: 'PAYMENT_GATEWAY',
            parameters: {
                gateway: 'your-gateway',
                gatewayMerchantId: 'your-id'
            }
        }
    }],
    transactionInfo: {
        totalPriceStatus: 'FINAL',
        totalPrice: '100.00',
        currencyCode: 'INR',
        countryCode: 'IN'
    }
}
```

---

## Support

### Resources
- [Google Pay Web Documentation](https://developers.google.com/pay/api/web)
- [Google Pay Integration Guide](https://developers.google.com/pay/api/web/guides/tutorial)
- [Payment Gateway Documentation](https://stripe.com/docs/google-pay)

### Common Questions

**Q: Is Google Pay free to integrate?**
A: Yes, but payment gateway charges apply.

**Q: Which countries support Google Pay?**
A: 40+ countries including India, US, UK, etc.

**Q: Can customers use Google Pay without a Google account?**
A: No, a Google account is required.

**Q: What cards are supported?**
A: Visa, Mastercard, American Express, and more.

---

## Migration History

### Applied Migration: `0039_order_payment_status_order_total_amount_and_more.py`

Changes:
- ✅ Added `payment_status` field to Order model
- ✅ Added `total_amount` field to Order model
- ✅ Added `transaction_id` field to Order model
- ✅ Updated `payment` field with choices

---

## Next Steps

1. ✅ Google Pay integration completed
2. ⏳ Configure production payment gateway
3. ⏳ Enable HTTPS on production server
4. ⏳ Test with real transactions
5. ⏳ Monitor payment analytics

---

## Success! 🎉

Your e-commerce project now supports **Google Pay** payments! Customers can enjoy:
- Fast checkout experience
- Secure payment processing
- Multiple payment options
- Real-time order tracking

Happy selling! 💰
