# fipstr.com

GitHub Pages serves one [NIP-05 record](public/.well-known/nostr.json) for
[`_@fipstr.com`](https://fipstr.com/.well-known/nostr.json?name=_).
Set the Nostr profile's `nip05` field to `_@fipstr.com`. Some clients display
this as `fipstr.com`, as described in [NIP-05](https://github.com/nostr-protocol/nips/blob/master/05.md).

## Updating the public key

1. Use `nak decode --pubkey <npub>` to convert a public `npub` into lowercase
   hex. Never put a secret key or seed phrase in this repository.
2. Update the value of `_` in `public/.well-known/nostr.json`.
3. Run `python3 check.py`, then push to `main`. GitHub Actions publishes only
   `public/` and includes the hidden `.well-known` directory.
4. Run `python3 check.py --live` after deployment. It checks HTTPS, browser
   access, and that the server returns only the expected name and public key.

## Hosting

The apex domain uses one Namecheap ALIAS record pointing to the GitHub Pages
hostname. The HTTPS endpoint must serve JSON without redirects.
[search.fipstr.com](https://search.fipstr.com/) has a separate deployment.
