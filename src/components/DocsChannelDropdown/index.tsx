import type {ReactNode} from 'react';
import {useLocation} from '@docusaurus/router';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import DropdownNavbarItem from '@theme/NavbarItem/DropdownNavbarItem';
import type {Props as DropdownProps} from '@theme/NavbarItem/DropdownNavbarItem';

const CHANNELS = [
  {name: 'stable', baseUrl: '/'},
  {name: 'latest', baseUrl: '/latest/'},
];

type Props = Omit<DropdownProps, 'items' | 'label'>;

// The stable and latest channels are separate builds, so the links are plain
// page loads of the same page in the other channel, outside this baseUrl
export default function DocsChannelDropdown(props: Props): ReactNode {
  const {siteConfig} = useDocusaurusContext();
  const {pathname, hash} = useLocation();
  const current = siteConfig.customFields?.docsChannel as string;
  const page = pathname.slice(siteConfig.baseUrl.length);
  const items = CHANNELS.map(({name, baseUrl}) => ({
    html: name,
    href: `pathname://${baseUrl}${page}${hash}`,
    autoAddBaseUrl: false,
    target: '_self',
    className: name === current ? 'dropdown__link--active' : undefined,
  }));
  return <DropdownNavbarItem {...props} label={current} items={items} />;
}
