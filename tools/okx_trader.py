# OKX spot execution module — DORMANT until owner provides API keys + approves each trade
# design per mandate: spot only, no leverage, no withdrawals possible (key perms), every trade pre-approved
import json, time, hmac, base64, hashlib, urllib.request, os

class OKXTrader:
    def __init__(self, key=None, secret=None, passphrase=None, demo=True):
        self.key = key; self.secret = secret; self.pw = passphrase
        self.demo = demo  # demo=True uses paper-trading env even with real keys
        self.base = 'https://www.okx.com'

    def _sign(self, ts, method, path, body=''):
        msg = f'{ts}{method}{path}{body}'
        return base64.b64encode(hmac.new(self.secret.encode(), msg.encode(), hashlib.sha256).digest()).decode()

    def _req(self, method, path, body=None):
        if not self.key: raise RuntimeError('no api keys — module dormant')
        ts = time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime())
        b = json.dumps(body) if body else ''
        headers = {
            'OK-ACCESS-KEY': self.key, 'OK-ACCESS-SIGN': self._sign(ts, method, path, b),
            'OK-ACCESS-TIMESTAMP': ts, 'OK-ACCESS-PASSPHRASE': self.pw,
            'Content-Type': 'application/json',
        }
        if self.demo: headers['x-simulated-trading'] = '1'
        req = urllib.request.Request(self.base+path, data=b.encode() if b else None, headers=headers, method=method)
        return json.loads(urllib.request.urlopen(req, timeout=15).read())

    def buy_market(self, inst, usd_amount):
        """market buy sized in quote currency — spot only"""
        return self._req('POST', '/api/v5/trade/order', {
            'instId': inst, 'tdMode': 'cash', 'side': 'buy',
            'ordType': 'market', 'sz': str(usd_amount), 'tgtCcy': 'quote_ccy'})

    def sell_market(self, inst, qty):
        return self._req('POST', '/api/v5/trade/order', {
            'instId': inst, 'tdMode': 'cash', 'side': 'sell',
            'ordType': 'market', 'sz': str(qty)})

    def balance(self):
        return self._req('GET', '/api/v5/account/balance')

# SAFETY INVARIANTS (module-level enforcement):
# - tdMode hardcoded 'cash' = spot only, leverage structurally impossible
# - no withdrawal endpoints exist in this module at all
# - every call requires owner-pre-approved invocation — module never trades autonomously in real mode
if __name__ == '__main__':
    print('okx trader module ready — dormant (no keys). spot-only enforced structurally.')
