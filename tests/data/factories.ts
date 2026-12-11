import { faker } from '@faker-js/faker';
export interface Customer { firstName: string; lastName: string; postalCode: string }
export function makeCustomer(overrides: Partial<Customer> = {}): Customer {
  return { firstName: faker.person.firstName(), lastName: faker.person.lastName(),
    postalCode: faker.location.zipCode('#####'), ...overrides };
}
export function hash(value: string): number {
  let result = 0;
  for (const char of value) result = (result * 31 + char.charCodeAt(0)) | 0;
  return result >>> 0;
}
