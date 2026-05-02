import { Routes } from '@angular/router';
import { HomeComponent } from './components/home/home.component';
import { LoginComponent } from './components/login/login.component';
import { RegisterComponent } from './components/register/register.component';
import { GalleryComponent } from './components/gallery/gallery.component';
import { SearchComponent } from './components/search/search.component';
import { RecipeDetailComponent } from './components/recipe-detail/recipe-detail.component';
import { PersonalAreaComponent } from './components/personal-area/personal-area.component';
import { AdminPanelComponent } from './components/admin-panel/admin-panel.component';

export const routes: Routes = [
  { path: '', component: HomeComponent },
  { path: 'login', component: LoginComponent },
  { path: 'register', component: RegisterComponent },
  { path: 'gallery', component: GalleryComponent },
  { path: 'search', component: SearchComponent },
  { path: 'recipe/:id', component: RecipeDetailComponent },
  { path: 'personal', component: PersonalAreaComponent },
  { path: 'admin', component: AdminPanelComponent },
  { path: '**', redirectTo: '' } // ניתוב לכל כתובת לא מוכרת חזרה לבית
];