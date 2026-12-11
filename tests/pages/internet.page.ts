import { type Page, type Locator } from '@playwright/test';
export class DropdownPage {
  readonly dropdown: Locator; readonly selected: Locator;
  constructor(private readonly page: Page) {
    this.dropdown = page.locator('#dropdown'); this.selected = this.dropdown.locator('option:checked');
  }
  async open() { await this.page.goto('/dropdown'); }
  async select(value: string) { await this.dropdown.selectOption(value); }
}
export class CheckboxesPage {
  readonly boxes: Locator; readonly first: Locator; readonly second: Locator;
  constructor(private readonly page: Page) {
    this.boxes = page.locator('#checkboxes').getByRole('checkbox');
    this.first = this.boxes.nth(0); this.second = this.boxes.nth(1);
  }
  async open() { await this.page.goto('/checkboxes'); }
  async setStates() { await this.first.check(); await this.second.uncheck(); }
}
export class SliderPage {
  readonly slider: Locator; readonly value: Locator;
  constructor(private readonly page: Page) { this.slider = page.getByRole('slider'); this.value = page.locator('#range'); }
  async open() { await this.page.goto('/horizontal_slider'); }
  async setSteps(steps: number) {
    await this.slider.focus(); await this.slider.press('Home');
    for (let i=0; i<steps; i++) await this.slider.press('ArrowRight');
  }
}
export class AlertsPage {
  readonly result: Locator;
  constructor(private readonly page: Page) { this.result = page.locator('#result'); }
  async open() { await this.page.goto('/javascript_alerts'); }
  async respond(kind: 'Alert' | 'Confirm' | 'Prompt', answer?: string | false) {
    const pending = this.page.waitForEvent('dialog');
    const click = this.page.getByRole('button', {name:`Click for JS ${kind}`, exact:true}).click();
    const dialog = await pending;
    const data = {type: dialog.type(), message: dialog.message()};
    if (answer === false) await dialog.dismiss(); else await dialog.accept(answer);
    await click; return data;
  }
}
export class DynamicPage {
  readonly finish: Locator; readonly loading: Locator;
  private readonly startButton: Locator;
  constructor(private readonly page: Page) {
    this.finish=page.locator('#finish'); this.loading=page.locator('#loading');
    this.startButton=page.getByRole('button',{name:'Start',exact:true});
  }
  async open() { await this.page.goto('/dynamic_loading/2'); }
  async start() { await this.startButton.click(); }
}
export class UploadPage {
  readonly heading: Locator; readonly fileName: Locator;
  private readonly input: Locator; private readonly submit: Locator;
  constructor(private readonly page: Page) {
    this.heading=page.getByRole('heading',{name:'File Uploaded!'}); this.fileName=page.locator('#uploaded-files');
    this.input=page.locator('#file-upload'); this.submit=page.locator('#file-submit');
  }
  async open() { await this.page.goto('/upload'); }
  async upload(file: string) { await this.input.setInputFiles(file); await this.submit.click(); }
}
export class DownloadPage {
  readonly firstLink: Locator;
  constructor(private readonly page: Page) { this.firstLink=page.locator('.example a[href^="download/"]').first(); }
  async open() { await this.page.goto('/download'); }
  async downloadFirst() {
    const pending=this.page.waitForEvent('download'); await this.firstLink.click(); return await pending;
  }
}
export class AddRemovePage {
  readonly elements: Locator; private readonly addButton: Locator;
  constructor(private readonly page: Page) {
    this.elements=page.locator('#elements').getByRole('button',{name:'Delete',exact:true});
    this.addButton=page.getByRole('button',{name:'Add Element',exact:true});
  }
  async open() { await this.page.goto('/add_remove_elements/'); }
  async add() { await this.addButton.click(); }
  async removeFirst() { await this.elements.first().click(); }
}
export class WindowsPage {
  readonly heading: Locator; private readonly link: Locator;
  constructor(private readonly page: Page) {
    this.heading=page.getByRole('heading',{name:'Opening a new window'});
    this.link=page.getByRole('link',{name:'Click Here'});
  }
  async open() { await this.page.goto('/windows'); }
  async openNew() {
    const pending=this.page.context().waitForEvent('page'); await this.link.click();
    return new NewWindowPage(await pending);
  }
}
export class NewWindowPage {
  readonly heading: Locator;
  constructor(private readonly page: Page) { this.heading=page.getByRole('heading',{name:'New Window',exact:true}); }
  async close() { await this.page.close(); }
}
export class EditorPage {
  readonly editor: Locator;
  constructor(private readonly page: Page) { this.editor=page.frameLocator('#mce_0_ifr').locator('#tinymce'); }
  async open() { await this.page.goto('/iframe'); }
  async replaceText(text: string) { await this.editor.fill(text); }
}
