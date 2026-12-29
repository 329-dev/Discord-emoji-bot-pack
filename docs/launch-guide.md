# Launch guide

## Publish the catalog

After merging the catalog pull request, open **Settings → Pages → Build and deployment → Source** and select **GitHub Actions**. Run the **Build and publish catalog** workflow from the Actions tab on main if it has not deployed yet. The workflow's deployment summary shows the live URL.

## Publish a release

Once the changes are merged and validated, create a tag such as `v1.0.0` on main. The **Package release** workflow builds the full-pack ZIP and category ZIPs and attaches them to a GitHub release. Check the release after the workflow finishes.

## Repository topics

Suggested topics

- discord
- discord-bot
- discord-emoji
- emoji-pack
- icons
- png
- gif
- bot-assets

## Community announcement

Share in a relevant Discord developer community where project posts are welcome.

> I made a categorized icon pack for Discord bots and servers. It includes moderation, economy, ticket and animated icons. You can search the catalog, download individual icons or grab a whole category as a ZIP. Feedback and icon requests are welcome. https://github.com/329-dev/Discord-emoji-bot-pack

## Short social post

> Building a Discord bot? I put together a searchable icon pack with 2,000+ PNG and animated GIF assets, organized by use case. Browse and download the icons here: https://github.com/329-dev/Discord-emoji-bot-pack

Once Pages is live, add the catalog URL to the posts. Share a short screen recording of a search and a category download to show the experience.

## Maintain momentum

- Collect requests in issues and label approachable tasks `good first issue`.
- Group new icons into releases and describe what changed.
- Ask for feedback on missing categories in relevant communities.
- Share updates when there is a meaningful addition.
