import { test as base, expect } from './index';
import { DropdownPage, CheckboxesPage, SliderPage, AlertsPage, DynamicPage, UploadPage, DownloadPage, AddRemovePage, WindowsPage, EditorPage } from '../pages/internet.page';
import { TablesPage } from '../pages/tables.page';
type Fixtures = { dropdownPage: DropdownPage; checkboxesPage: CheckboxesPage; sliderPage: SliderPage; alertsPage: AlertsPage; dynamicPage: DynamicPage; uploadPage: UploadPage; downloadPage: DownloadPage; addRemovePage: AddRemovePage; windowsPage: WindowsPage; editorPage: EditorPage; tablesPage: TablesPage };
export const test = base.extend<Fixtures>({
  dropdownPage: async ({page},use) => { const object=new DropdownPage(page); await object.open(); await use(object); },
  checkboxesPage: async ({page},use) => { const object=new CheckboxesPage(page); await object.open(); await use(object); },
  sliderPage: async ({page},use) => { const object=new SliderPage(page); await object.open(); await use(object); },
  alertsPage: async ({page},use) => { const object=new AlertsPage(page); await object.open(); await use(object); },
  dynamicPage: async ({page},use) => { const object=new DynamicPage(page); await object.open(); await use(object); },
  uploadPage: async ({page},use) => { const object=new UploadPage(page); await object.open(); await use(object); },
  downloadPage: async ({page},use) => { const object=new DownloadPage(page); await object.open(); await use(object); },
  addRemovePage: async ({page},use) => { const object=new AddRemovePage(page); await object.open(); await use(object); },
  windowsPage: async ({page},use) => { const object=new WindowsPage(page); await object.open(); await use(object); },
  editorPage: async ({page},use) => { const object=new EditorPage(page); await object.open(); await use(object); },
  tablesPage: async ({page},use) => { const object=new TablesPage(page); await object.open(); await use(object); },
});
export { expect };
